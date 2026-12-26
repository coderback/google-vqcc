# VQCC Briefing — what we know as of 26 Dec 2026

Compiled from the Kaggle competition pages, forum, top public notebooks, the companion paper and related literature.
Numbers labelled (obs) were read off Kaggle; (calc) are our own arithmetic; (paper) come from arXiv:2610.23832.
Re-verify anything that matters — the leaderboard and public frontier move daily.

---

## 1. Competition facts

- Host: Google Quantum AI. Featured, $150,000 total. Kaggle id 161954, forum id 12630171.
- Timeline (all 23:59 UTC): start 22 Oct 2026; **entry + team-merger deadline 13 Jan 2027**; notebook publishing disabled after 13 Jan; **final submission 20 Jan 2027**.
- Max team size 5. Max 5 submissions/day. Choose 2 final submissions. Scoring takes ~45 min per submission.
- Public LB uses ~50% of tests; private uses a fresh secret salt.
- Tobi has joined; **0 submissions so far** (as of 26 Dec).

### Prizes
- Leaderboard: 1st $50k, 2nd $25k, 3rd $10k, 4th–6th $5k each.
- Mid-competition milestone $10k (already awarded at 20 Nov).
- Longest Leader $10k (Entangled Team is effectively locked in).
- **Single-task prizes: $10k each** for best selected submission on each of invsqrt / dqi / dfthcsos. All three tasks in that submission must satisfy the generator rule (official reference generators are allowed for the other two tasks).

### Host clarification on prize eligibility (forum topic 768065, 15 Dec)
- Winners must deliver an Apache-2.0 artifact (source, rebuild instructions, methodology doc) that programmatically generates every submitted .kmx/.kmb.
- Not eligible: external pre-compiled .kmx/.kmb as input, embedded raw circuit text, unexplained gate/table dumps.
- Allowed: official reference generators + starter submission.npz; permissive public generators with attribution; your own generators (incl. re-implementations of publicly described ideas).
- Saved search/fit outputs (npz, angles) are fine **if you include the code that finds them** (bit-identical reruns not required) and the generator deterministically emits the exact submitted files.
- Reusing open-source .kmx/.kmb is fine for leaderboard rank and medals, just not cash.
- Several unanswered follow-ups (decoded kernels, saved JSON gate programs, tables without their search code). Treat these grey areas conservatively.

### Open correctness question (forum topic 755427, unanswered)
For dfthcsos, SCORING_README defines ANGLE_k as an XOR oracle on every target input, but the verifier only checks word states reached by the forward/reverse traversal from zero. A demo showed a 3-CX edit that passes the verifier but is wrong on 7,952/15,904 off-path inputs. **Do not exploit this.**

---

## 2. Scoring

Score = geometric mean over 3 tasks of (cost_ref / cost). A 1% cut on any one task raises the score ~0.33%.

| Task | Cost | Notes |
|---|---|---|
| invsqrt (fusion, Benchmark I) | Q × C, C = Toffolis + T/4 (rotations priced in T: 0.56·log2(1/ε)+5.3 T each) | Map \|x>\|0> → e^{2πi/√x}\|x>\|0> for x ∈ [1, 3,133,452], 22-qubit register `x`. Every input tested 64×; every shot must pass, phase within 2^-24/√x turns. No luck involved. |
| dqi (Benchmark II) | R(ε⁺) × Q² × T | Reversible RS(4095,4025) syndrome decoder over GF(2^12). Syndromes S0..S69 (70×12 = 840 qubits — a hard floor), classical record E0..E4094. Restore syndromes, apply phase (−1)^Σ popcount(e_j ∧ M_j). 102,400 shots; failures allowed. |
| dfthcsos (chemistry, Benchmark III) | λ_eff × T_tot × Q_tot | FeMoCo (N=76, η=113). Submit angle-loader circuits angle_k_0..n-1 (.kmb/.kmx, each ≤128 qubits) + submission.npz with factorisation (U, W, H2_I, H1_I, Hsym_lower) and Givens tree (tree_edges). |

### dqi repetition factor (paper)
R(ε) = ln2 / (−ln(1/2 + 2√ε)). R(1e-5)=1.02, R(1e-4)=1.06, R(1e-3)=1.21, R(1e-2)=1.94. ε⁺ ≥ 1/16 gets no finite score.
Zero failures in 102,400 shots → ε⁺ ≈ 8.7e-4 → **R ≈ 1.19 floor even for a perfect decoder.** Each observed failure costs ~0.46% of dqi cost ≈ 0.153% of overall score (RezOps briefing).

### dfthcsos cost model (paper, App. A)
- λ_eff = √(E_gap · (2Λ − E_gap)).
- Rejected if Λ ≤ 49.0 Ha, E_gap ≤ 3.914898 Ha, either energy error > 20 mHa (ε1 one-body, ε2 two-body ≤ 0.020 Ha), or any ANGLE circuit > 128 qubits.
- Λ = ‖h1'‖* + ¼ Σ_ℓ (|w_ℓB| + Σ_b |w_ℓb|)², w_ℓB = W_ℓ + Σ_b w_ℓb.
- E_SOS = −ηβ1 − (‖h1'‖* − Tr h1') − ½ Σ_ℓ |W_ℓ|²; E_gap = E_upper − E_SOS with E_upper = −22140.27335 Ha.
- **Symmetry shift (S, β1) is fixed from the baseline; any submitted shift is ignored** → BLISS-style shift tricks are unavailable; gains must come from the factorisation.
- Free parameters: ranks R, B, C; unit vectors via the Givens tree + angles; weights w, W; tree topology + child order; angle precision b_rot; batch size J.
- Each Givens step is a b_t-bit controlled adder costing 2b_t − 1 Toffolis. Outer/Inner state-prep costs are fixed heuristics, never re-synthesised.
- T_tot = Angle circuits (one forward + one reverse pass) + heuristic Outer/Inner/Givens costs. Q_tot = persistent registers + largest temporary workspace.

---

## 3. Baselines vs public frontier

| Task | Reference | Public best (24–25 Dec) | Ratio |
|---|---|---|---|
| invsqrt | Q=260, 7,735 Toffoli, 1 T, 37 rotations, C≈7,988, S≈2.08e6 | 36 qubits, cost ≈58,597 (C≈1,628) | 35.4× |
| dqi | Q=1,893, T=5,725,461 Toffoli, S≈2.44e13 | 900 qubits, ~315k Toffolis/shot, cost ≈3.045e11 (zero-failure) | 80.3× |
| dfthcsos | cost 3,355,599,588 | 405 qubits, T 12,856, cost ≈2.440e8 | 13.8× |

Best-per-task geometric mean ≈ 33.946 (obs 33.94667 on the board).

**Headroom estimate (calc, unverified):** public chem implies λ_eff ≈ 2.44e8 / (405 × 12,856) ≈ 46.9 Ha. At both floors λ_eff ≈ √(3.9149 × (98 − 3.9149)) ≈ 19.2. Whether the floors are reachable within 20 mHa is unknown — verify in recon.

Reference circuit structure (paper):
- invsqrt: normalise x by shifting out leading zero pairs → QROM-fed cubic polynomial on [1,2] (two halves, rescaled for [2,4)) → one Newton–Raphson step → shift by s → one Z_POW per output bit → uncompute. Baseline sub-costs: Horner 1,071, squaring 442, mantissa multiply 1,043, final NR multiply 867, denormalisation shift 30·n_p CSWAPs.
- dqi: half extended-Euclid key-equation solver → Chien search over 4,095 positions → Forney → uncompute. Baseline uses a 63-Toffoli Karatsuba GF(2^12) multiplier (prior hand-tuned work: 51) and 315-Toffoli Itoh–Tsujii inversion.

Public frontier lineages (see notebooks): invsqrt = maoxin123's 36-qubit design + borrowed-qubit carries + phase-block edits (lijiancheng123 064a11bf); dqi = maoxin123's 900-qubit decoder lineage edited by Atakan Aldemir (f49a1192, e00da566 cheaper by 0.057%); chem = assembled family at 243,995,920 (Ertuğrul Özer J5 Portfolio and others).

---

## 4. Leaderboard (26 Dec ~01:40 UTC, obs)

- 5,669 teams. #1 Entangled Team 37.857; #2 Cong Lu 37.684 (solo, 14-day-old account, 32 subs); #3 Z³C¹onverG¹ence 37.138; #4 VAGO Superposition 36.805; #6 36.281 (last prize place).
- Gold ≥ 35.18 (rank ≤ 21). Silver ≈ 33.953. Bronze ≈ 33.947. A 206-team tie at 33.94667; ties broken by earlier submission.
- Ranks ~200–1,000 all sit at 33.94–33.95 (public-notebook copies).
- Cut needed on ONE task to reach: gold ≈10%, top-6 ≈18%, #1 ≈28% (calc). Top score is 11.5% above public best → at least one task is far below the public frontier for the leaders.
- Private board redraws dqi failures → the plateau will reshuffle.

---

## 5. Lessons from prior verifiable-circuit competitions

ECDSA.fail (arXiv:2609.09582), 86% Q×T reduction by 100+ participants:
- Big wins were architectural (dialog-GCD record-and-replay; ping-pong GCD), not polish.
- Agents did NOT find key techniques sitting in prior literature — cross-domain retrieval is a human edge.
- Plateaus broke with new contributors/models/circuit families.
- Workflows that worked: fresh-context subagents in separate git worktrees returning compact conclusions; persistent loops with diminishing-return checkpoints; versioned skills; append-only experiment memory incl. failures + assumptions; route bake-offs; cross-model review; every claim reproduced before acceptance.
- Pitfalls: nonce hunting for clean validation draws; bounds that only hold on the finite validation set; approximation trading; single-scalar objective bias.

RSA-2048 LLM loop (arXiv:2611.31158): researcher-frozen objective/margins/checks; biggest win = **batch-sharing QROM lookups** (~÷k lookup cost); rolling ANF with local uncomputation; two-tier verification.

---

## 6. Literature map

- Companion paper: Khattar et al., arXiv:2610.23832 (kickmix, verification, all three benchmarks). Also in competition data as verifiable_circuit_compilation.pdf.
- kickmix origin: Babbush et al., arXiv:2603.28846.
- Chemistry: Low et al., PRX 2025 "Faster electronic structure quantum simulation by spectrum amplification" (sum-of-squares + spectral amplification, DF–THC hybrid factorisation); Lee et al., PRX Quantum 2021 (THC); BLISS-THC (Caesura et al., arXiv:2501.06165 — regularised THC fitting, CP3 init from Cholesky vectors); RC-DF (arXiv:2212.07957); BLISS LP (arXiv:2409.18277, one-norm table for FeMoco variants).
- DQI: Khattar et al., arXiv:2510.10967 (optimized DQI circuits, reversible RS decoder); Jordan et al., Nature 2025; Rosmanis arXiv:2601.15171.
- GF(2^m) multiplication: Vandaele arXiv:2501.16136; Yosri & Gavinsky arXiv:2511.20618; Kim et al. ePrint 2022/1095; tensor-decomposition / flip-graph Toffoli minimisation arXiv:2602.15285 (Toffoli count of a bilinear map = CP rank).
- invsqrt: Rubin et al., PNAS 2024 (stopping power, arXiv:2308.12352).
- Agentic circuit optimisation: arXiv:2610.31352, 2611.09822, 2611.18504.

---

## 7. Strategy thesis (to be tested in recon)

1. **Chemistry (dfthcsos) is the primary target.** Least compressed (13.8×), largest apparent λ_eff headroom, mostly classical numerical optimisation (regularised factorisation fitting, rank/precision search) — fits an ML skill set. 1.4× on chem alone ≈ 38.0 overall (> current #1); 2× ≈ 42.8.
2. invsqrt is optional second front (needs a genuinely different algorithm to beat 36 qubits).
3. dqi: avoid — 840-qubit floor, R≈1.19 floor, hundreds of teams polishing.
4. Immediate safety net: submit a 33.94667 public plateau notebook (medal tie; earlier = better tie-break). Requires Tobi's approval.
5. Cut-off: if no beat of public chem by ~Day 7 of build, bank the medal and reassess.

## 8. Compute

- Verifier is CPU-only. Kaggle notebooks: ~30 GPU-h/week (P100 or 2×T4), 12 h sessions; competition data mounted there.
- Modal: $30/month free credits. Lightning AI: ~15 credits/month. Colab free as backup.
- Azure credits (Tobi's, expire 28 Jan 2027): CPU VMs only — use for verifier runs and parallel loops.
- kickmix is on PyPI (`pip install kickmix`).

## 9. Known gotchas

- Forum reports (Dec 2026) that Claude Opus 5.6 safeguards flagged this competition's circuit work; some entrants switched to Opus 5.5.
- The public board hides per-task splits; you cannot see which task the leaders improved.
- `teamFileDeadline` in the API shows 2026-12-29 — check what it means.
