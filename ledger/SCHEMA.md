# Ledger schema (ledger/ledger.jsonl, one JSON object per line, append-only)

{
  "id": "exp-0001",
  "time_utc": "2026-12-26T10:00:00Z",
  "phase": "recon|build",
  "task": "invsqrt|dqi|dfthcsos|all",
  "agent": "who ran it",
  "hypothesis": "what we expected and why",
  "assumption": "what must be true for this to work",
  "change": "what was changed (files, params)",
  "artifact_sha256": "hash of candidate files",
  "salts": ["default", "s1", "s2", "s3", "s4"],
  "result": {"pass": true, "cost": 0, "Q": 0, "T": 0, "extra": {}},
  "verdict": "ACCEPT|REJECT|INFO",
  "checker": "who verified, if accepted",
  "budget": {"turns": 0, "minutes": 0, "gpu_hours": 0},
  "notes": "why it worked or failed; what to try next",
  "sources": ["urls / credits"]
}
