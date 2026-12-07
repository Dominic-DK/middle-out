# Lens L3 — Internal Proposals, Architecture Adoption & Executive Pitches

- **Lens ID**: `L3`
- **Default Topology**: `bridge` (Left Pilot Proof & Guardrails × Hinge Proposal × Right Executive KPIs & Objections)
- **Primary Outputs**: 1-page executive briefs (`exec_brief`), architecture RFCs, budget/investment pitches, objection defense cards

---

## 1. Allowed Atom Categories (Enforced by `verify_middle_out.py`)

### Left Ledger (`left_ledger.json`) — Proposal Evidence & Engineering Reality
- `PILOT_METRIC`: Measured accuracy, throughput, reliability, or sample benchmark results from real or stratified tests.
- `UNIT_ECONOMICS`: Exact per-query cost, latency (`p50`/`p95`), infra footprint, or build/maintenance hours.
- `SAFETY_GUARD`: Deterministic gates, zero-retention routing, fallback paths, rollback switches, and audit boundaries.
- `TRADEOFF`: Honest scope limits, failure modes, and what this proposal explicitly refuses to promise.

### Right Reality (`right_reality.json`) — Decision-Maker Reality & Friction
- `DECISION_KPI`: The metrics executives, auditors, or investors actually get judged on this quarter.
- `STATUS_QUO_COST`: Hidden cost of doing nothing—manual labor hours, silent error rates, missed SLA, or shadow IT risk.
- `OBJECTION`: The sharpest skeptical question the room will ask ("Why not use our existing vendor?", "What if it leaks confidential data?").
- `ORG_CONSTRAINT`: Real procurement, compliance, legacy integration, or staffing ceilings.

---

## 2. Conditioned Scout Instructions

- **Left Scout Brief**: Pull only script-measured numbers and real failure audits—no inflated projections. Explicitly record what failed in smaller pilots and how it was fixed.
- **Right Scout Brief**: Map the room before writing. Gather actual past review comments, compliance rules, budget ceilings, and the strongest "no" argument a skeptical stakeholder will raise.

---

## 3. Recommended Collision Arc (`exec_brief`)

1. **Status-Quo Exposure**: `C01_SCALE_IRONY` or `C07_COUNTER_MYTH` — Show the hidden cost of the current workflow against a small, verifiable pilot delta.
2. **Alternative Elimination**: `C02_ELIMINATION_LOCK` — Pre-emptively answer "why not X?" using org constraints and measured gaps.
3. **Risk Jujitsu**: `C03_JUJITSU_FLIP` — Present strict guardrails (`SAFETY_GUARD` / `TRADEOFF`) directly against audit anxieties (`OBJECTION`).
4. **Decision Gate**: `C08_CHAIN_CALLBACK` — Tie the concrete ask and reversible exit criterion back to the opening KPI.
