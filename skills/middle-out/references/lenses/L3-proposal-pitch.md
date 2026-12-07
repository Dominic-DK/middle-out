# Lens L3 — Internal Proposals, Architecture Adoption & Executive Pitches

- **Lens ID**: `L3`
- **Event Domain**: `decision_governance` (`Decision & Defense Events`)
- **Default Topology**: `bridge` (Left Pilot Proof & Guardrails × Hinge Proposal × Right Decision KPIs & Objections)
- **Primary Outputs**: 1-page executive briefs (`exec_brief`), architecture RFCs, budget/investment pitches, objection defense decks

---

## 1. Allowed Atom Categories (Enforced by `verify_middle_out.py`)

### Left Ledger (`left_ledger.json`) — Proposal Evidence & Engineering Reality
- `PILOT_METRIC`: Measured accuracy, throughput, reliability, or benchmark results from real or stratified tests.
- `UNIT_ECONOMICS`: Exact per-query cost, latency (`p50`/`p95`), infra footprint, or build/maintenance hours.
- `SAFETY_GUARD`: Deterministic gates, zero-retention routing, fallback paths, rollback switches, and audit boundaries.
- `TRADEOFF`: Honest scope limits, failure modes, and what this proposal explicitly refuses to promise.

### Right Reality (`right_reality.json`) — Decision-Maker Reality & Friction
- `DECISION_KPI`: Metrics executives, auditors, or investors actually get judged on this quarter.
- `STATUS_QUO_COST`: Hidden cost of doing nothing—manual labor hours, silent error rates, missed SLA, or shadow IT risk.
- `OBJECTION`: Sharpest skeptical question the room will ask ("Why not use our existing vendor?", "What if it leaks confidential data?").
- `ORG_CONSTRAINT`: Real procurement, compliance, legacy integration, or staffing ceilings.

---

## 2. Allowed Emitted Event Types (`collisions.json["events"]`)

- `STATUS_QUO_COST_OPEN`: Contrasts measured `STATUS_QUO_COST` with `PILOT_METRIC` / `UNIT_ECONOMICS` (`J01_PROPORTION_CONTRAST` / `J06_ASSUMPTION_INVERSION`).
- `OBJECTION_DEFENSE`: Answers every recorded `OBJECTION` directly using verified pilot evidence or elimination logic (`J02_CONSTRAINT_ELIMINATION` / `J06_ASSUMPTION_INVERSION`).
- `GUARDRAIL_ASSURANCE`: Binds a concrete `SAFETY_GUARD` to an `ORG_CONSTRAINT` or risk objection (`J03_BOUNDARY_REFRAME`).
- `EXPLICIT_TRADEOFF`: States a real `TRADEOFF` upfront against `DECISION_KPI` so reviewers see clear boundaries (`J03_BOUNDARY_REFRAME`).
- `ROLLBACK_COMMIT_CLOSE`: Closes with a phased adoption gate, measured KPI trigger, and explicit rollback condition (`J07_COMPOUND_CALLBACK`).

---

## 3. Domain Gates Activated Automatically for `L3`

- `D_L3_OBJECTION_COVERAGE`: Every Right `OBJECTION` atom must be explicitly joined in at least one emitted event (`[E_UNANSWERED_OBJECTION]`).
- `D_L3_HONEST_TRADEOFF` (`standard`/`deep`): At least one Left `TRADEOFF` or `SAFETY_GUARD` atom must be joined in emitted events.
