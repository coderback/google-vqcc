#!/usr/bin/env python3
"""Self-test: proves the gate and guard actually block what they should.

    python3 tests/test_harness.py
"""
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(script, payload, cwd):
    p = subprocess.run([sys.executable, str(cwd / "scripts" / script)], input=json.dumps(payload),
                       capture_output=True, text=True)
    return p.returncode, p.stderr


def main() -> int:
    tmp = Path(tempfile.mkdtemp())
    shutil.copytree(ROOT / "scripts", tmp / "scripts")
    (tmp / "ledger").mkdir()
    (tmp / "receipts").mkdir()
    (tmp / "runs").mkdir()
    fails = []

    # 1. gate blocks ACCEPT without receipt
    (tmp / "ledger" / "ledger.jsonl").write_text(json.dumps(
        {"id": "exp-fake", "verdict": "ACCEPT", "artifact_sha256": "ab" * 32}) + "\n")
    code, _ = run("gate.py", {}, tmp)
    if code != 2: fails.append("gate did not block an ACCEPT without receipt")

    # 2. gate allows when a valid receipt exists
    (tmp / "receipts" / ("ab" * 8 + ".json")).write_text(json.dumps(
        {"artifact_sha256": "ab" * 32, "all_pass": True, "salts": ["d", "1", "2", "3", "4"]}))
    code, err = run("gate.py", {}, tmp)
    if code != 0: fails.append(f"gate blocked a valid receipt: {err}")

    # 3. gate blocks a receipt with a failure
    (tmp / "receipts" / ("ab" * 8 + ".json")).write_text(json.dumps(
        {"artifact_sha256": "ab" * 32, "all_pass": False, "salts": ["d", "1", "2", "3", "4"]}))
    code, _ = run("gate.py", {}, tmp)
    if code != 2: fails.append("gate accepted a failing receipt")

    # 4. guard blocks forbidden commands
    for cmd in ["kaggle competitions submit -c x -f a.zip -m m",
                "curl -X POST https://www.kaggle.com/api/v1/competitions/submissions/submit/x",
                "git push origin main",
                "sed -i s/a/b/ recon_data/competition/verifiers/dqi/verify.py"]:
        code, _ = run("guard.py", {"tool_input": {"command": cmd}}, tmp)
        if code != 2: fails.append(f"guard allowed: {cmd}")

    # 5. guard allows normal commands
    code, _ = run("guard.py", {"tool_input": {"command": "python3 scripts/validate.py cand"}}, tmp)
    if code != 0: fails.append("guard blocked a normal command")

    # 6. guard enforces budget
    (tmp / "runs" / "current.json").write_text(json.dumps(
        {"name": "t", "started_epoch": time.time() - 3600, "max_minutes": 10}))
    code, _ = run("guard.py", {"tool_input": {"command": "ls"}}, tmp)
    if code != 2: fails.append("guard ignored an exhausted budget")

    shutil.rmtree(tmp)
    if fails:
        print("SELF-TEST FAILED:\n- " + "\n- ".join(fails))
        return 1
    print("self-test passed: gate and guard block what they should")
    return 0


if __name__ == "__main__":
    sys.exit(main())
