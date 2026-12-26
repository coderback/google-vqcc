---
name: verify
description: Scores a candidate submission with the unchanged official VQCC verifiers across 5+ salts via scripts/validate.py and logs the result. Use to score any candidate.
---
# Verify

1. First time only: `python3 scripts/hash_verifiers.py recon_data/competition/verifiers` (records hashes, makes verifiers read-only).
2. Run `python3 scripts/validate.py <candidate_dir> --salts default s1 s2 s3 s4 --ledger-id <id>`.
3. Append a ledger entry (ledger/SCHEMA.md) with the artifact hash from the output. Use verdict ACCEPT only after the checker agent confirms; otherwise INFO or REJECT.
4. The Stop hook (scripts/gate.py) will refuse to let the session end if an ACCEPT has no passing receipt.

`run_task()` in validate.py is a skeleton until recon sections 03/04 fill in the real verifier calls. Until then it fails closed.
