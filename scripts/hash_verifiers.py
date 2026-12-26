#!/usr/bin/env python3
"""Record sha256 of every official verifier file and make them read-only.

Run ONCE, right after downloading the competition data:
    python3 scripts/hash_verifiers.py recon_data/competition/verifiers

Writes verifier_hashes.txt at the repo root. validate.py refuses to score if any hash changes.
"""
import hashlib
import os
import stat
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "verifier_hashes.txt"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    vdir = Path(sys.argv[1]).resolve()
    if not vdir.is_dir():
        print(f"not a directory: {vdir}")
        return 1
    if OUT.exists():
        print(f"{OUT.name} already exists; refusing to overwrite. Delete it by hand only if Tobi approves.")
        return 1
    lines = []
    for p in sorted(vdir.rglob("*")):
        if p.is_file():
            lines.append(f"{sha256(p)}  {p.relative_to(ROOT)}")
            mode = p.stat().st_mode
            p.chmod(mode & ~(stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH))
    OUT.write_text("\n".join(lines) + "\n")
    print(f"hashed and locked {len(lines)} files -> {OUT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
