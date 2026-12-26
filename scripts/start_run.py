#!/usr/bin/env python3
"""Start a budgeted run. The guard hook blocks Bash once the time cap passes.

    python3 scripts/start_run.py recon --minutes 480
    python3 scripts/start_run.py --end
"""
import argparse
import json
import time
from pathlib import Path

RUN = Path(__file__).resolve().parent.parent / "runs" / "current.json"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("name", nargs="?", default="run")
    ap.add_argument("--minutes", type=float, default=180)
    ap.add_argument("--end", action="store_true")
    a = ap.parse_args()
    RUN.parent.mkdir(exist_ok=True)
    if a.end:
        if RUN.exists():
            RUN.rename(RUN.with_name(f"ended-{int(time.time())}.json"))
        print("run ended")
        return
    RUN.write_text(json.dumps({"name": a.name, "started_epoch": time.time(), "max_minutes": a.minutes}))
    print(f"run '{a.name}' started, cap {a.minutes:.0f} min")


if __name__ == "__main__":
    main()
