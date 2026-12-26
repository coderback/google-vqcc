# Ideas backlog (append-only; credit every idea)

| # | Task | Idea | Source / credit | Est. gain | Cost to test | Status |
|---|---|---|---|---|---|---|
| 1 | dfthcsos | Regularised factorisation fit minimising Λ and E_gap jointly under ε1, ε2 ≤ 20 mHa (BLISS-THC style loss, CP3 init from Cholesky vectors) | Caesura et al. arXiv:2501.06165; Lee et al. PRX Quantum 2021 | large? | medium | open |
| 2 | dfthcsos | Rank sweep (R, B, C): trade Λ against QROM/qubit cost | paper App. A | medium | low | open |
| 3 | dfthcsos | Per-batch angle precision b_rot reduction + Givens tree reshaping (adders cost 2b_t−1) | paper App. A | small–medium | low | open |
| 4 | dfthcsos | Batch-shared QROM lookups in angle loaders | arXiv:2611.31158 (biggest win there) | medium | medium | open |
| 5 | invsqrt | Different algorithm to break the 36-qubit plateau (fewer work qubits) | — | ~4% overall per 4 qubits | high | open |
| 6 | dqi | Lower-CP-rank GF(2^12) multiplier via flip-graph search | arXiv:2602.15285 | small | medium | parked |
