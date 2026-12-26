# vqcc — Bounded Autonomous ML Harness for Google Quantum AI VQCC

A Claude Code harness for the Kaggle competition *Google Quantum AI - Verifiable Quantum Circuit Compilation*.
Agents research and build; hard-coded gates make sure only verifier-backed results count and nothing leaves without Tobi.

## Layout

| Path | Purpose |
|---|---|
| `CLAUDE.md` | Mission, the six bounds, working rules. Loaded automatically by Claude Code. |
| `docs/BRIEFING.md` | Everything learned so far: scoring, rules, frontier, leaderboard, literature, strategy thesis. |
| `tasks/TASK_01_RECON.md` | First task: full reconnaissance, prove the truth gate, propose Phase 2, then stop. |
| `scripts/validate.py` | **Truth gate.** Runs the unchanged verifiers on 5+ salts, writes a receipt. Fails closed until `run_task()` is implemented in recon. |
| `scripts/gate.py` | **Stop hook.** Session cannot end while any ledger ACCEPT lacks a passing receipt. |
| `scripts/guard.py` | **PreToolUse hook (Bash).** Blocks submit/publish/push (CLI *and* direct API), edits to verifiers, and all Bash once the run's time budget is spent. |
| `scripts/hash_verifiers.py` | Records verifier sha256s once and makes them read-only. |
| `scripts/start_run.py` | Starts/ends a budgeted run (time cap enforced by guard). |
| `tests/test_harness.py` | Self-test proving gate and guard block what they should. |
| `.claude/agents/` | `kaggle-recon` (section analyst), `lit-scout` (prior art), `checker` (runs validate.py only). |
| `.claude/skills/` | `/kaggle-recon` (runs the recon), `/verify` (score a candidate). |
| `.claude/settings.json` | Deny rules + hook wiring. |
| `ledger/`, `receipts/`, `ideas.md` | Append-only experiment log, validation receipts, credited idea backlog. |
| `gen/`, `fit/` | Generators and factorisation optimiser (Phase 2). |

## Setup (on your machine)

```bash
cd vqcc
git init && git add -A && git commit -m "VQCC harness scaffold + briefing"
pip install kaggle kickmix
# Kaggle token: kaggle.com → Settings → API → Create New Token → ~/.kaggle/kaggle.json
kaggle competitions list -s quantum      # auth check
python3 tests/test_harness.py            # must print "self-test passed"
claude
```

Hooks in `.claude/settings.json` run when you trust the folder in Claude Code.

## Kick-off prompt (paste into Claude Code)

```
Read CLAUDE.md, docs/BRIEFING.md and tasks/TASK_01_RECON.md.
Run /kaggle-recon: study every part of the VQCC competition — overview, rules, data,
verifiers, code, models, discussion and leaderboard — and write the 12 recon files.
Implement run_task() in scripts/validate.py and prove the gate (sample submission passes
on 5 salts, a broken candidate fails). Reproduce the baseline (1.0) and the public best per task.
Treat the BRIEFING as hypotheses to confirm or correct. Do not build, fit or submit anything.
When done, give me the 10-line summary and the Phase 2 plan, and wait for my approval.
```

## Known limits

- The checker still has Bash; it is instructed to run only validate.py, and the guard + deny rules block edits to verifiers/receipts, but it is not a sandbox.
- The guard enforces a time cap, not a token cap. Watch spend, and put turn caps in `/goal` conditions.
- Forum reports say one model version's safeguards flagged this competition's circuit work. If Claude Code refuses, switch models rather than rewording.
- Submitting stays manual: build and validate here, submit from Kaggle yourself.
