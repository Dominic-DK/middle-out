# Lens L5 — Investigative Essays, Postmortems & Keynote Arcs

- **Lens ID**: `L5`
- **Event Domain**: `narrative_thesis` (`Narrative & Turn Events`)
- **Default Topology**: `bridge` (Left First-Hand Trail & Mistakes × Hinge Thesis × Right Industry Dogma & Reader Fatigue)
- **Primary Outputs**: Technical essays (`essay_outline`), engineering postmortems, conference keynotes, long-form narrative posts

---

## 1. Allowed Atom Categories (Enforced by `verify_middle_out.py`)

### Left Ledger (`left_ledger.json`) — First-Hand Trail & Evidence
- `TURNING_POINT`: Exact experiment, incident, or measurement that broke an old assumption.
- `MISTAKE_LOG`: Specific wrong hypothesis or operational failure mode documented honestly.
- `MEASURED_DELTA`: Concrete before/after numbers proving what changed once the framing flipped.
- `ARTIFACT_DETAIL`: Vivid, verifiable concrete details (exact error code, log line, config flag, timing trace, spec clause).

### Right Reality (`right_reality.json`) — Reader World & Conventional Wisdom
- `CONVENTIONAL_MYTH`: Neat best-practice slogan repeated routinely in blog posts and talks.
- `SILENT_FATIGUE`: Unspoken exhaustion practitioners feel while trying to follow that slogan in production.
- `SHIFTING_TIDE`: Broader technological, economic, or workflow shift making the old advice brittle right now.

---

## 2. Allowed Emitted Event Types (`collisions.json["events"]`)

- `DOGMA_BREAK_OPEN`: Opens inside the concrete tension where `CONVENTIONAL_MYTH` collides with `MEASURED_DELTA` or `TURNING_POINT` (`J06_ASSUMPTION_INVERSION` / `J01_PROPORTION_CONTRAST`).
- `FAILED_HYPOTHESIS_CONFESSION`: Unpacks a documented `MISTAKE_LOG` or failure trap against `SHIFTING_TIDE` / `SILENT_FATIGUE` (`J04_HIDDEN_CAUSE_LINK` / `J01_PROPORTION_CONTRAST`).
- `COUNTERINTUITIVE_REVERSAL`: Reveals the structural boundary or opposing pattern that produced `MEASURED_DELTA` (`J05_SYMMETRIC_DIVERGENCE` / `J03_BOUNDARY_REFRAME`).
- `FULL_CIRCLE_PRINCIPLE`: Eliminates both extremes and returns to the opening scene with a durable, testable rule (`J02_CONSTRAINT_ELIMINATION` / `J07_COMPOUND_CALLBACK`).

---

## 3. Domain Gates Activated Automatically for `L5`

- `D_L5_SELF_MISTAKE`: Requires `>= 1` Left `MISTAKE_LOG` atom joined in emitted events (`[E_NO_SELF_SCAR]`).
- `D_L5_CALLBACK_CLOSURE` (`standard`/`deep`): Final emitted event must use `J07_COMPOUND_CALLBACK` or `FULL_CIRCLE_PRINCIPLE`.
