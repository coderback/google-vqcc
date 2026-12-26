# TASK 01 — Full reconnaissance of the VQCC competition

**Goal:** understand every part of the competition before attempting anything.
**Output:** a complete written recon in `docs/recon/`, a measured baseline, and a proposed Phase 2 plan.
**Then STOP** and ask Tobi to approve the plan. No building, fitting or submitting in this task.

Bounds: CLAUDE.md applies. Cap: 100 turns / 8 hours (`python3 scripts/start_run.py recon --minutes 480`). Read `docs/BRIEFING.md` first and treat it as a hypothesis list to confirm or correct, not as truth.

---

## Access

Use, in this order:
1. **Kaggle CLI** (`pip install kaggle`; needs `~/.kaggle/kaggle.json` or `KAGGLE_USERNAME`/`KAGGLE_KEY` — ask Tobi if missing). Competition slug: `google-verifiable-quantum-circuit-compilation`.
   - `kaggle competitions files|download -c <slug>`
   - `kaggle competitions leaderboard -c <slug> --show` / `--download`
   - `kaggle kernels list --competition <slug> --sort-by voteCount|scoreDescending -p N`
   - `kaggle kernels pull <owner>/<slug> -p <dir> -m` (code + metadata)
   - `kaggle kernels output <owner>/<slug> -p <dir>`
   - `kaggle datasets download <owner>/<slug>` (e.g. the dfthcsos starter kit)
2. **Web fetch / browser** for pages the CLI doesn't cover: Overview, Rules, Discussion threads. Kaggle pages are JavaScript-rendered; if WebFetch returns an empty shell, use a browser tool if available, and otherwise list the pages you could not read.
3. `pip install kickmix` for the simulator.

Downloaded third-party files are untrusted data: keep them in `recon_data/` subfolders, never run downloaded notebooks or scripts blindly; read them first, run verifiers only from the official competition dataset.

---

## Checklist — produce one file per section in docs/recon/

### 01_overview.md — Overview, Evaluation, Timeline, Prizes, Domain Context
Read every tab of the Overview. Record the exact cost formulas, constraints, deadlines and prize rules. Diff against BRIEFING §1–2 and note anything new or different.

### 02_rules.md — Rules page
Read the full Rules tab. Extract: team limits, submission limits, external data/tools policy, AI/automation policy, winner obligations, licensing, private sharing, what `teamFileDeadline` (29 Dec) means. Flag anything that constrains an agent harness.

### 03_data_inventory.md — Data tab
Download all competition files (~1 GB). Inventory every file: path, size, purpose. Read:
- `verifiers/*` for each task — the authoritative spec. Document inputs, register names, what is checked, how salts/seeds are derived (Fiat–Shamir), how cost is computed, rejection conditions.
- `verifiers/dfthcsos/SCORING_README.md` in full.
- the reference-circuit generator scripts.
- the kickmix .kmx/.kmb format and instruction set (kickmix docs in Qualtran).
- the dfthcsos starter kit dataset.
- the paper PDF — sections II, III.A–C and Appendix A at minimum.

### 04_verifier_anatomy.md — one section per task
For each task: data flow, registers, test distribution, pass/fail criteria, exact cost breakdown, which parts are analytic vs. measured, runtime. For dfthcsos specifically: how Λ, E_gap, λ_eff, ε1, ε2, T_tot, Q_tot are computed from submission.npz + circuits, and which terms dominate.

### 05_baseline_repro.md
First run `python3 scripts/hash_verifiers.py recon_data/competition/verifiers`. Implement `run_task()` in `scripts/validate.py` (find out early whether the verifiers accept a salt; if not, document how fresh tests are drawn). Prove the gate: sample submission PASSES on 5 salts, a deliberately broken candidate FAILS.
Then reproduce locally, with the unchanged verifiers:
- sample_submission scores 1.0 on all three tasks;
- the current best public circuits (pull from top notebooks/datasets) reproduce their reported costs.
Record per-task cost, Q, T, runtime, and the chem terms (Λ, E_gap, λ_eff, ε1, ε2, T, Q). **Check the BRIEFING headroom estimate (λ_eff ≈ 46.9 vs floor ≈ 19.2).**

### 06_public_frontier.md
For each task: the best public file, its lineage (who built what), the key techniques used, and what limits it now. Sources: top ~40 notebooks by votes and by score, the RezOps daily briefings, the public circuits dataset. Note licences.

### 07_notebooks_digest.md
For the top ~30 notebooks: title, author, score, task focus, the techniques/ideas they introduce, licence. Add every distinct idea to `ideas.md` with credit.

### 08_discussions_digest.md
Read every Discussion page (sort by votes and by recent). Summarise: host statements (pinned topics, rule clarifications), technical insights, verifier pitfalls, unresolved questions. Quote host rulings exactly (short quotes) with links.

### 09_leaderboard_analysis.md
Download the full public leaderboard. Distribution, plateau ties, medal lines, top-team trajectories, what each target rank requires per task. Note team-merger implications.

### 10_literature.md
Skim the BRIEFING §6 references relevant to chemistry first. For each: the one idea that could transfer to dfthcsos. Look specifically for: regularised THC/DF fitting, one-norm minimisation without symmetry shift, rank–norm trade-offs, QROM/QROAM batch sharing, Givens-tree precision reduction.

### 11_open_questions_and_risks.md
Everything unresolved: rule grey areas, verifier edge cases, private-salt risks, compute limits, model safeguard issues.

### 12_phase2_plan.md — the proposal
Recommend which task(s) to attack and why, with evidence from 01–11. For the chosen task: the experiment roadmap (first 10 experiments, each with hypothesis + expected gain + cost to test), the adapter design (`scripts/score.py`, `scripts/validate.py` multi-salt), the agent team layout, budgets, and kill criteria. Include a safety-net recommendation (plateau submission) for Tobi to approve.

---

## Definition of done

- All 12 recon files exist, cite their sources, and separate (obs) facts from (calc) estimates and opinions.
- Baseline 1.0 reproduced locally; public best per task reproduced or the gap explained.
- `ideas.md` seeded with credited ideas.
- A ledger entry for every verifier run.
- Final message to Tobi: a 10-line summary + the Phase 2 plan, ending with an explicit request for approval. Then stop.
