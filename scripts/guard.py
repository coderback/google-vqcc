#!/usr/bin/env python3
"""PreToolUse hook for Bash. Two jobs:
1. Block forbidden actions (submitting, publishing, pushing, editing verifiers) however they are phrased.
2. Enforce the budget: once runs/current.json's time cap is exceeded, block further Bash calls.

Exit 2 = block the tool call; the stderr message goes back to the agent.
"""
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUN = ROOT / "runs" / "current.json"

FORBIDDEN = [
    (r"kaggle\s+competitions\s+submit", "Kaggle submissions need Tobi's approval"),
    (r"kaggle\s+kernels\s+push", "publishing notebooks needs Tobi's approval"),
    (r"kaggle\s+datasets\s+(create|version)", "publishing datasets needs Tobi's approval"),
    (r"kaggle\.com/api/v1/competitions/[^ ]*submi", "direct Kaggle API submission is forbidden"),
    (r"kaggle\.com/api/i/competitions\.[A-Za-z]*Submi", "direct Kaggle API submission is forbidden"),
    (r"\bgit\s+push\b", "pushing needs Tobi's approval"),
    (r"(rm|mv|chmod|sed\s+-i|tee|>)\s*[^|;&]*recon_data/competition/verifiers", "verifier files are read-only"),
    (r"verifier_hashes\.txt", "verifier_hashes.txt is managed by hash_verifiers.py only"),
]


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0
    cmd = (payload.get("tool_input") or {}).get("command", "") or ""

    for pattern, why in FORBIDDEN:
        if re.search(pattern, cmd, re.IGNORECASE):
            if "hash_verifiers.py" in cmd and "verifier_hashes" in pattern:
                continue
            print(f"BLOCKED by guard: {why}. Command: {cmd[:200]}", file=sys.stderr)
            return 2

    if RUN.exists():
        try:
            run = json.loads(RUN.read_text())
            elapsed_min = (time.time() - float(run["started_epoch"])) / 60
            if elapsed_min > float(run["max_minutes"]):
                print(f"BUDGET EXHAUSTED: run '{run.get('name')}' used {elapsed_min:.0f} of "
                      f"{run['max_minutes']} minutes. Write your summary to the ledger and stop.",
                      file=sys.stderr)
                return 2
        except Exception as e:
            print(f"guard: unreadable runs/current.json ({e}); fix it before continuing.", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
