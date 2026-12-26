#!/usr/bin/env python3
"""The truth gate. Scores a candidate with the UNCHANGED official verifiers across several salts
and writes a receipt. Only a receipt from this script can back an ACCEPT in the ledger.

    python3 scripts/validate.py <candidate_dir> --salts default s1 s2 s3 s4 [--ledger-id exp-0007]

<candidate_dir> must contain: invsqrt.kmb|kmx, dqi.kmb|kmx, dfthcsos/ (angle_k_*.kmb|kmx + submission.npz).

STATUS: skeleton. The per-task verifier commands (run_task) must be filled in during recon
sections 03/04, once the verifier entry points and salt mechanism are known. Until then this
script fails closed: it never reports PASS.
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HASHES = ROOT / "verifier_hashes.txt"
RECEIPTS = ROOT / "receipts"
TASKS = ("invsqrt", "dqi", "dfthcsos")


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_dir(d: Path) -> str:
    h = hashlib.sha256()
    for p in sorted(d.rglob("*")):
        if p.is_file():
            h.update(str(p.relative_to(d)).encode())
            h.update(sha256_file(p).encode())
    return h.hexdigest()


def check_verifiers_unchanged() -> None:
    if not HASHES.exists():
        sys.exit("FAIL: verifier_hashes.txt missing. Run scripts/hash_verifiers.py first.")
    for line in HASHES.read_text().splitlines():
        if not line.strip():
            continue
        digest, rel = line.split("  ", 1)
        p = ROOT / rel
        if not p.exists() or sha256_file(p) != digest:
            sys.exit(f"FAIL: verifier file changed or missing: {rel}. Refusing to score.")


def run_task(task: str, candidate: Path, salt: str) -> dict:
    """TODO (recon 03/04): call the official verifier for `task` on `candidate` with `salt`.

    Must return {"pass": bool, "cost": float, "Q": int, "T": float, "extra": {...}}.
    For dfthcsos, extra must include lambda, egap, lambda_eff, eps1, eps2.
    Parse the verifier's own printed output; never compute cost yourself.
    If the verifier cannot take a salt, document how fresh tests are obtained instead.
    """
    raise NotImplementedError("validate.py: run_task not implemented yet (fill in during recon)")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("candidate")
    ap.add_argument("--salts", nargs="+", default=["default", "s1", "s2", "s3", "s4"])
    ap.add_argument("--ledger-id", default="")
    args = ap.parse_args()

    cand = Path(args.candidate).resolve()
    if not cand.is_dir():
        sys.exit(f"FAIL: not a directory: {cand}")
    if len(args.salts) < 5:
        sys.exit("FAIL: need the default salt plus at least 4 others.")

    check_verifiers_unchanged()
    artifact = sha256_dir(cand)

    results, all_pass = {}, True
    for task in TASKS:
        results[task] = {}
        for salt in args.salts:
            try:
                r = run_task(task, cand, salt)
            except NotImplementedError as e:
                sys.exit(f"FAIL (closed): {e}")
            results[task][salt] = r
            all_pass &= bool(r.get("pass"))

    receipt = {
        "artifact_sha256": artifact,
        "candidate": str(cand.relative_to(ROOT)) if cand.is_relative_to(ROOT) else str(cand),
        "salts": args.salts,
        "results": results,
        "all_pass": all_pass,
        "ledger_id": args.ledger_id,
        "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "verifier_hashes_sha256": sha256_file(HASHES),
    }
    RECEIPTS.mkdir(exist_ok=True)
    out = RECEIPTS / f"{artifact[:16]}.json"
    out.write_text(json.dumps(receipt, indent=2))
    print(("PASS" if all_pass else "FAIL") + f" receipt={out.relative_to(ROOT)} artifact={artifact}")
    return 0 if all_pass else 2


if __name__ == "__main__":
    sys.exit(main())
