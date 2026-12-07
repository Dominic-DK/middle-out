# Lens L4 — Comparative Strategy & Reverse-Engineered Build-vs-Buy

- **Lens ID**: `L4`
- **Default Topology**: `bridge` (Left System Reality × Hinge Decision × Right Vendor/Competitor Primary Audit)
- **Primary Outputs**: Elimination decision matrices (`exec_brief`), vendor teardowns, technical due-diligence memos

---

## 1. Allowed Atom Categories (Enforced by `verify_middle_out.py`)

### Left Ledger (`left_ledger.json`) — Internal System Ground Truth
- `WORKLOAD_REALITY`: Actual data shape, document formats, query distribution, or real traffic patterns (not synthetic ideals).
- `BOTTLENECK_DATA`: Measured breakdown of where current failures or costs actually concentrate.
- `OPS_CEILING`: Team headcount, hardware limits, offline/on-prem constraints, and maintenance tolerance.
- `MUST_KEEP`: Non-negotiable invariants (license compatibility, data residency, deterministic verification).

### Right Reality (`right_reality.json`) — External Market & Candidate Primary Audit
- `VENDOR_REALITY`: Verified capabilities from source code, pricing pages, or live API tests—never unchecked marketing claims.
- `DOC_CODE_GAP`: Discrepancies between a tool's README/landing page and its actual implementation or limits.
- `LICENSE_TRAP`: Restrictive licenses, usage-based pricing cliffs, telemetry clauses, or redistribution blockers.
- `FAILURE_CASE`: Documented production regressions, issue-tracker deadlocks, or abandoned maintenance signals.

---

## 2. Conditioned Scout Instructions

- **Left Scout Brief**: Quantify the real workload first. Never evaluate tools against a generic feature checklist; evaluate only against measured bottlenecks.
- **Right Scout Brief**: Read primary artifacts (`LICENSE`, source files, issue trackers, changelogs). Flag inaccessible sources honestly rather than guessing.

---

## 3. Recommended Collision Arc

1. **Myth Check**: `C07_COUNTER_MYTH` — Expose where industry popularity clashes with your actual workload distribution.
2. **Constraint Elimination**: `C02_ELIMINATION_LOCK` — Disqualify candidates one by one where `DOC_CODE_GAP` or `LICENSE_TRAP` hits `MUST_KEEP`.
3. **Mirror Tradeoff**: `C06_MIRROR_PARADOX` — Contrast opposing architectural bets across the same operational axis.
4. **Commit & Steal List**: `C08_CHAIN_CALLBACK` — Name the final choice, what to borrow from rejected candidates, and the exact rollback condition.
