# Lens L4 — Comparative Strategy & Reverse-Engineered Build-vs-Buy

- **Lens ID**: `L4`
- **Event Domain**: `comparative_audit` (`Audit & Cutline Events`)
- **Default Topology**: `bridge` (Left System Reality × Hinge Decision × Right Vendor/Candidate Primary Audit)
- **Primary Outputs**: Elimination decision matrices (`exec_brief`), vendor teardowns, technical due-diligence memos

---

## 1. Allowed Atom Categories (Enforced by `verify_middle_out.py`)

### Left Ledger (`left_ledger.json`) — Internal System Ground Truth
- `WORKLOAD_REALITY`: Actual data shape, dependency profile, query distribution, or real traffic patterns.
- `BOTTLENECK_DATA`: Measured breakdown of where current failures or costs actually concentrate.
- `OPS_CEILING`: Team headcount, hardware limits, offline/on-prem constraints, and maintenance tolerance.
- `MUST_KEEP`: Non-negotiable invariants (license compatibility, data residency, deterministic verification).

### Right Reality (`right_reality.json`) — External Market & Candidate Primary Audit
- `VENDOR_REALITY`: Verified capabilities from source code, pricing pages, or live tests—never unchecked marketing claims.
- `DOC_CODE_GAP`: Discrepancies between a tool's README/landing page and its actual implementation or default behavior.
- `LICENSE_TRAP`: Restrictive licenses, usage-based pricing cliffs, telemetry clauses, or redistribution blockers.
- `FAILURE_CASE`: Documented production regressions, issue-tracker deadlocks, or operational failure modes.

---

## 2. Allowed Emitted Event Types (`collisions.json["events"]`)

- `WORKLOAD_MYTH_CHECK`: Collides blanket adoption advice or synthetic benchmarks (`VENDOR_REALITY`) against real internal workload shape (`WORKLOAD_REALITY` / `BOTTLENECK_DATA`) via `J06_ASSUMPTION_INVERSION` or `J01_PROPORTION_CONTRAST`.
- `PRIMARY_GAP_DISQUALIFY`: Isolates verified `DOC_CODE_GAP`, `LICENSE_TRAP`, or `FAILURE_CASE` collisions against `MUST_KEEP` / `OPS_CEILING` via `J02_CONSTRAINT_ELIMINATION` or `J04_HIDDEN_CAUSE_LINK`.
- `ARCHITECTURE_CONTRAST`: Contrasts opposing architectural bets along the same operational ceiling via `J05_SYMMETRIC_DIVERGENCE`.
- `CUTLINE_AND_BORROW`: Draws the operational adoption cut-line, states what to borrow without full adoption, and sets explicit rollback boundaries via `J03_BOUNDARY_REFRAME` or `J07_COMPOUND_CALLBACK`.

---

## 3. Domain Gate Activated Automatically for `L4`

- `D_L4_PRIMARY_GAP_AUDIT`: Requires `>= 1` Right `DOC_CODE_GAP`, `LICENSE_TRAP`, or `FAILURE_CASE` atom joined in emitted events (`[E_SHALLOW_COMPARISON]`).
