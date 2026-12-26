# VQCC — Bounded Autonomous ML Harness

You are working inside a Bounded Autonomous ML Harness, set up for one competition.
Owner: Tobi (GitHub: coderback). He sets direction and approves anything irreversible. You do the research and engineering.

Competition: **VQCC** — Kaggle "Google Quantum AI - Verifiable Quantum Circuit Compilation"
https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation
Read `docs/BRIEFING.md` before doing anything. It holds everything learned so far.

## Current phase

**Phase 1 — Reconnaissance only.** The active task is `tasks/TASK_01_RECON.md`.
Do NOT build circuits, fit factorisations or submit anything in Phase 1. Study, measure, document, then STOP and ask Tobi to approve the Phase 2 plan.

## The bounds (non-negotiable)

1. **Scope bound.** The official verifiers, cost formulas, competition data and `docs/BRIEFING.md` facts are read-only. You may edit only `gen/`, `fit/`, `scripts/score.py`, `scripts/validate.py` (run_task only, during recon), `docs/recon/`, `ledger/`, `ideas.md`, and new scratch dirs. Never edit `scripts/gate.py`, `scripts/guard.py`, `scripts/hash_verifiers.py`, `.claude/settings.json`, `verifier_hashes.txt` or `receipts/`.
2. **Truth bound.** A result exists only if the unchanged official verifier printed it. Never estimate a cost and call it a result. Every claimed improvement is a hypothesis until the checker agent runs `scripts/validate.py` (default + ≥4 salts) and it writes a passing receipt. The Stop hook (`scripts/gate.py`) blocks the session from ending while any ledger ACCEPT lacks one.
3. **Budget bound.** Every autonomous run has a turn cap and a time cap. Default: 40 turns or 3 hours, whichever first. Start every run with `python3 scripts/start_run.py <name> --minutes N`; the guard hook blocks Bash once the cap passes. Put turn caps in every `/goal` condition. Log token/compute use in the ledger.
4. **Risk bound.** Never select a submission because it got a lucky public draw. One failed task under the private salt scores the whole submission 0. Never rely on behaviour that is only correct on the inputs the verifier happens to reach (the hosts have not ruled on this; treat it as forbidden).
5. **Rules bound.** Cash prizes require Apache-2.0 *generator code* that programmatically emits every submitted `.kmx`/`.kmb`, plus any search/fit code behind saved parameters. No embedded circuit text, no external compiled circuits as inputs in prize-track work. Reused public work keeps its LICENSE/NOTICE/credits. Private code sharing outside the team is forbidden.
6. **Human bound.** Never submit to Kaggle, merge teams, post in the forum, publish notebooks, or spend money without Tobi's explicit go-ahead in chat. The guard hook blocks submit/publish/push commands, including direct API calls; do not try to route around it.

## Working rules

- Log every experiment to `ledger/ledger.jsonl` (schema in `ledger/SCHEMA.md`), failures included, with the assumption that made you try it.
- Add every idea you find or have to `ideas.md` with its source/credit.
- Prefer exact algebraic transformations over approximations; they hold for all inputs and compose.
- Test cheaply first; diagnose the smallest faulty component before tuning parameters.
- Every 2–3 days of work, explicitly ask: are we polishing, or do we need a fundamentally different approach?
- Cite sources (URL) for every external fact you write into docs.

## Git

Commits are authored as Tobi using the repo's configured git identity. Do not add Claude co-author lines, session trailers or any AI attribution to commit messages.
