#!/usr/bin/env python3
"""Stop hook: blocks the agent from finishing while any ledger ACCEPT lacks a valid receipt.

Every ledger entry with verdict ACCEPT must have artifact_sha256 matching a receipt in receipts/
that has all_pass == true, at least 5 salts, and the current verifier_hashes.txt digest.
On violation: exit 2 with the reason on stderr (Claude Code feeds it back and keeps the agent working).
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "ledger" / "ledger.jsonl"
RECEIPTS = ROOT / "receipts"
HASHES = ROOT / "verifier_hashes.txt"


def main() -> int:
    try:
        json.load(sys.stdin)  # hook payload; read and ignore
    except Exception:
        pass
    if not LEDGER.exists():
        return 0
    hashes_digest = hashlib.sha256(HASHES.read_bytes()).hexdigest() if HASHES.exists() else None
    problems = []
    for n, line in enumerate(LEDGER.read_text().splitlines(), 1):
        if not line.strip():
            continue
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            problems.append(f"ledger line {n}: invalid JSON")
            continue
        if e.get("verdict") != "ACCEPT":
            continue
        art = e.get("artifact_sha256", "")
        rp = RECEIPTS / f"{art[:16]}.json"
        if not art or not rp.exists():
            problems.append(f"{e.get('id', f'line {n}')}: ACCEPT without a validate.py receipt")
            continue
        r = json.loads(rp.read_text())
        if r.get("artifact_sha256") != art:
            problems.append(f"{e.get('id')}: receipt artifact hash mismatch")
        elif not r.get("all_pass"):
            problems.append(f"{e.get('id')}: receipt shows a failure")
        elif len(r.get("salts", [])) < 5:
            problems.append(f"{e.get('id')}: fewer than 5 salts validated")
        elif hashes_digest and r.get("verifier_hashes_sha256") != hashes_digest:
            problems.append(f"{e.get('id')}: receipt made with different verifier files")
    if problems:
        print("TRUTH GATE: unverified wins in the ledger. Fix or downgrade them to REJECT/INFO:\n- "
              + "\n- ".join(problems), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
