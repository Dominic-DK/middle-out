# Two-Layer Collision Grammar: Neutral Join Operators (`J01`–`J07`) × Category-Typed Event Emission

Plain listing (`Left` spec dump) or generic sympathy (`Right` cliché) is never a collision.
A collision occurs only when **verified atoms from opposite sides (or `>= 2` entities) reframe each other across the hinge**.

In `middle-out` v2.0, collision synthesis is strictly split into **two orthogonal layers** so roast/marketing tone never contaminates analytical, documentary, or governance domains:

1. **Layer 1 — Universal Structural Join Operators (`join_operator`, `J01`–`J07`)**: Tone-neutral logical operations describing *how* Left and Right atoms connect structurally.
2. **Layer 2 — Category-Typed Event Emission (`event_type`, sealed per lens `L1`–`L6`)**: Domain-specific events emitted into `collisions.json["events"]`. Emitting a foreign event type (e.g., `RICOCHET_JAB` inside `L2` Dialogue or `L4` Strategy) fails deterministic verification immediately (`[E_WRONG_CATEGORY_EVENT]`).

---

## Part 1 — Universal Structural Join Operators (`J01`–`J07`)

Every event in `collisions.json["events"]` declares one `join_operator` from this tone-neutral catalog.

### `J01_PROPORTION_CONTRAST` — Scale & Proportion Contrast
- **Definition**: Place two verified magnitudes, scopes, frequencies, or costs on the same scale so a non-obvious structural disproportion becomes unmistakable—without mockery.
- **Join formula**: `High-scale / capability atom` × `Disproportionate bottleneck, overhead, or gap` -> clear structural contrast.
- **Use for**: Opening hooks (`L1`, `L2`, `L3`, `L5`, `L6`) when the numerical or categorical contrast carries real weight.
- **Avoid**: Trivial deltas (e.g., 10% variance) or mocking personal traits outside `L6`.

### `J02_CONSTRAINT_ELIMINATION` — Constraint-Based Elimination
- **Definition**: Filter default alternatives or competing hypotheses against concrete failure modes, invariants, or operational limits until only the viable boundary remains.
- **Join formula**: `Right ALT_FAILURE / OBJECTION / DOC_CODE_GAP` × `Left MECHANISM / MUST_KEEP / SAFETY_GUARD` -> justified elimination.
- **Use for**: Core proof sections in `L1`, `L3`, `L4`, and explanatory boundary segments in `L2` and `L5`.
- **Avoid**: Strawmanning alternatives without cited failure atoms.

### `J03_BOUNDARY_REFRAME` — Explicit Limit & Tradeoff Reframing
- **Definition**: Connect a deliberate constraint, scope boundary, or tradeoff on one side directly to a risk, compliance requirement, or failure mode on the other side so the boundary's purpose is clear.
- **Join formula**: `Left CONSTRAINT / TRADEOFF / BOUNDARY_CASE` × `Right HIDDEN_ANXIETY / OBJECTION / PRACTICAL_DILEMMA` -> boundary clarity.
- **Use for**: Honest tradeoff analysis (`L3`, `L4`), boundary checks in podcasts (`L2`), and guardrail positioning (`L1`).
- **Avoid**: Spinning genuine defects with no protective or architectural benefit.

### `J04_HIDDEN_CAUSE_LINK` — Surface Symptom to Underlying Mechanism
- **Definition**: Connect a recurring frustration, confusion, or failure on the Right to the underlying technical, operational, or historical mechanism uncovered on the Left.
- **Join formula**: `Right SILENT_FATIGUE / LISTENER_QUESTION / ALT_FAILURE` × `Left MECHANISM_DETAIL / SCAR / ARTIFACT_DETAIL` -> causal clarity.
- **Use for**: Unpacking why something breaks or confuses practitioners (`L1`, `L2`, `L5`).
- **Avoid**: Speculative root causes not backed by primary documentation or measurements.

### `J05_SYMMETRIC_DIVERGENCE` — Mirror Trajectory / Perspective Split
- **Definition**: Place two actors, architectures, or interpretive stances starting from the same premise that diverge in opposite directions along a shared axis.
- **Join formula**: `Path or Stance A` × `Opposite Path or Stance B` along `Shared Axis` -> crisp structural divergence.
- **Use for**: Two-host perspective splits in `L2` dialogues, opposing architectural bets in `L4`, and cast contrasts in `L6`.
- **Avoid**: Pairing unrelated subjects that do not share a real underlying axis.

### `J06_ASSUMPTION_INVERSION` — Empirical Assumption Inversion
- **Definition**: Collide a widely repeated assumption, default intuition, or naming misconception on the Right with a sharp primary spec or measurement on the Left.
- **Join formula**: `Right COMMON_ASSUMPTION / CONVENTIONAL_MYTH / OBJECTION` × `Left PRIMARY_FACT / EMPIRICAL_DELTA / PILOT_METRIC` -> frame inversion.
- **Use for**: First-minute podcast hooks (`L2`), strategy/essay openings (`L4`, `L5`), and executive reality checks (`L3`).
- **Avoid**: Contrarianism unsupported by primary sources.

### `J07_COMPOUND_CALLBACK` — Compounding Synthesis Callback
- **Definition**: Re-bind an atom introduced in an earlier beat with a newly introduced atom in the closing beat so the ending synthesizes the entire arc instead of repeating a generic summary.
- **Join formula**: `Opening Beat Atom(s)` + `Late-Arc Atom(s)` -> closing synthesis.
- **Use for**: Closing blocks across all lenses (`L1`–`L6`).

---

## Part 2 — Category-Typed Event Emission (`LENS_EVENT_TYPES`)

Step 0 seals `allowed_event_types` into `hinge.json["gate_plan"]` based on the chosen lens (`L1`–`L6`). Every emitted card in `collisions.json["events"]` must declare an `event_type` belonging strictly to its active lens:

| Lens | `event_domain` | Allowed Emitted Event Types (`event_type`) |
| :--- | :--- | :--- |
| **`L1` Product Positioning** | `positioning` | `WORKFLOW_GAP_OPEN`, `WORKAROUND_ELIMINATION`, `HIDDEN_TRAP_REVEAL`, `GUARDRAIL_TRUST_BRIDGE`, `PROOF_ACTION_CALLBACK` |
| **`L2` Dialogue / Podcast / Panel** | `dialogue_inquiry` | `COUNTERINTUITIVE_OPEN`, `LISTENER_QUESTION_BRIDGE`, `PERSPECTIVE_SPLIT`, `CAUSE_MECHANISM_UNPACK`, `BOUNDARY_CHECK`, `SYNTHESIS_CALLBACK` |
| **`L3` Proposal / RFC / Pitch** | `decision_governance` | `STATUS_QUO_COST_OPEN`, `OBJECTION_DEFENSE`, `GUARDRAIL_ASSURANCE`, `EXPLICIT_TRADEOFF`, `ROLLBACK_COMMIT_CLOSE` |
| **`L4` Comparative Strategy** | `comparative_audit` | `WORKLOAD_MYTH_CHECK`, `PRIMARY_GAP_DISQUALIFY`, `ARCHITECTURE_CONTRAST`, `CUTLINE_AND_BORROW` |
| **`L5` Essay / Postmortem** | `narrative_thesis` | `DOGMA_BREAK_OPEN`, `FAILED_HYPOTHESIS_CONFESSION`, `COUNTERINTUITIVE_REVERSAL`, `FULL_CIRCLE_PRINCIPLE` |
| **`L6` Comedy Roast (Opt-In)** | `roast_stage` | `TABLE_TENSION_OPEN`, `RICOCHET_JAB`, `PERSONA_GAP_ROAST`, `SELF_DEPRECATION_FLIP`, `CAST_CALLBACK_FINALE` |
