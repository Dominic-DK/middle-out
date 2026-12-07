# Lens L1 — Product Positioning, Launches & Sales Narratives

- **Lens ID**: `L1`
- **Event Domain**: `positioning` (`Positioning & Conversion Events`)
- **Default Topology**: `bridge` (Left Builder/Product Truth × Hinge Product × Right Target Reality)
- **Primary Outputs**: Social threads (`threads_4p`), landing hero & comparison sections, launch posts, founder cold emails (`cold_email`)

---

## 1. Allowed Atom Categories (Enforced by `verify_middle_out.py`)

### Left Ledger (`left_ledger.json`) — Builder / Product Truth
- `ORIGIN_SPARK`: Concrete moment of breakage or friction that forced the builder to create the hinge.
- `METRIC`: Verified numbers (latency, cost, footprint, error reduction, benchmark count, zero-dependency facts).
- `SCAR`: Failed earlier versions, dead ends, undocumented platform traps discovered the hard way.
- `CONSTRAINT`: Deliberate boundaries *not* built or locked down (read-only mode, manual confirmation, offline-only, fatal lock guards).
- `MECHANISM`: Exact technical or workflow lever that makes the hinge work without hand-waving.

### Right Reality (`right_reality.json`) — Target Audience & Alternatives
- `DAILY_IRONY`: Gap between the target's sophisticated setup and the manual workaround they still tolerate daily.
- `ALT_FAILURE`: Verifiable failure modes of the obvious alternatives the target already knows.
- `HIDDEN_ANXIETY`: Quiet operational fear experts hold (rogue automation, secret leaks, branch collisions, vendor lock-in).
- `VERNACULAR`: Exact complaints, idioms, and mental models captured from real user issues or forums.

---

## 2. Allowed Emitted Event Types (`collisions.json["events"]`)

- `WORKFLOW_GAP_OPEN`: Collides an advanced target workflow (`DAILY_IRONY`) with the concrete manual bottleneck (`ORIGIN_SPARK` / `MECHANISM`) via `J01_PROPORTION_CONTRAST`.
- `WORKAROUND_ELIMINATION`: Disqualifies failing status-quo alternatives (`ALT_FAILURE`) using the hinge's architecture (`MECHANISM`) via `J02_CONSTRAINT_ELIMINATION` or `J05_SYMMETRIC_DIVERGENCE`.
- `HIDDEN_TRAP_REVEAL`: Exposes an undocumented technical trap (`SCAR`) explaining why users gave up earlier (`VERNACULAR` / `ALT_FAILURE`) via `J04_HIDDEN_CAUSE_LINK`.
- `GUARDRAIL_TRUST_BRIDGE`: Connects a deliberate product boundary (`CONSTRAINT`) directly to the expert user's fear (`HIDDEN_ANXIETY`) via `J03_BOUNDARY_REFRAME`.
- `PROOF_ACTION_CALLBACK`: Loops back to the opening friction with verified proof (`METRIC`) and a concrete next command via `J07_COMPOUND_CALLBACK`.

---

## 3. Recommended Collision Arc (`threads_4p` / Launch Narrative)

1. **Beat 1 (Open)**: `WORKFLOW_GAP_OPEN` (`J01_PROPORTION_CONTRAST`) — Frame the concrete daily gap.
2. **Beat 2 (Eliminate & Reveal)**: `WORKAROUND_ELIMINATION` (`J02_CONSTRAINT_ELIMINATION`) + `HIDDEN_TRAP_REVEAL` (`J04_HIDDEN_CAUSE_LINK`).
3. **Beat 3 (Guardrail Bridge)**: `GUARDRAIL_TRUST_BRIDGE` (`J03_BOUNDARY_REFRAME`) — Turn a strict boundary into a clear safety guarantee.
4. **Beat 4 (Callback & Action)**: `PROOF_ACTION_CALLBACK` (`J07_COMPOUND_CALLBACK`) — Close with verified metric + runnable command + link in final block only (`D_L1_THREAD_LINK_HYGIENE`).
