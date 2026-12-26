---
name: kaggle-recon
description: Runs the Phase 1 reconnaissance of the VQCC Kaggle competition section by section. Use when asked to study, investigate or recon the competition.
---
# Kaggle recon

1. Read CLAUDE.md, docs/BRIEFING.md and tasks/TASK_01_RECON.md. Run `python3 tests/test_harness.py`; stop if it fails.
2. `python3 scripts/start_run.py recon --minutes 480`.
3. Check Kaggle CLI auth (`kaggle competitions list -s quantum`). If it fails, ask Tobi for credentials.
4. Download competition files into recon_data/competition/, then immediately run `python3 scripts/hash_verifiers.py recon_data/competition/verifiers`.
5. Dispatch the kaggle-recon subagent once per section (01–10), in parallel where independent; sections 04–05 depend on 03.
6. In section 04/05, implement `run_task()` in scripts/validate.py from the real verifier entry points and salt mechanism, then prove it: the sample submission must PASS at 1.0 on all salts, and a deliberately broken candidate must FAIL.
7. Write 11_open_questions_and_risks.md and 12_phase2_plan.md yourself from the section outputs.
8. Commit docs/recon/, ideas.md, scripts/validate.py (authored as Tobi, no AI trailers). `python3 scripts/start_run.py --end`.
9. Send Tobi the 10-line summary and the approval request. Stop.
