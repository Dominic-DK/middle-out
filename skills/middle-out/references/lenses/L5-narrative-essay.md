# Lens L5 — Myth-Busting Essays, Retrospectives & Keynote Arcs

- **Lens ID**: `L5`
- **Default Topology**: `bridge` (Left First-Hand Evidence & Scars × Hinge Thesis × Right Industry Dogma & Reader Fatigue)
- **Primary Outputs**: Technical essays (`essay_outline`), engineering postmortems, conference keynotes, long-form narrative posts

---

## 1. Allowed Atom Categories (Enforced by `verify_middle_out.py`)

### Left Ledger (`left_ledger.json`) — First-Hand Trail & Evidence
- `TURNING_POINT`: The exact experiment, incident, or conversation that broke an old assumption.
- `MISTAKE_LOG`: Specific wrong hypothesis the author held and wasted real effort testing.
- `MEASURED_DELTA`: Concrete before/after numbers proving what changed once the framing flipped.
- `ARTIFACT_DETAIL`: Vivid, verifiable concrete details (exact log line, file structure, timing trace, commit diff).

### Right Reality (`right_reality.json`) — Reader World & Conventional Wisdom
- `CONVENTIONAL_MYTH`: The neat best-practice slogan everyone repeats in blog posts and talks.
- `SILENT_FATIGUE`: The unspoken exhaustion practitioners feel while trying to follow that slogan in production.
- `SHIFTING_TIDE`: Broader technological, economic, or workflow shift making the old advice brittle right now.

---

## 2. Conditioned Scout Instructions

- **Left Scout Brief**: Mine real git history, experiment logs, failed commits, and dated notes. An essay with zero `MISTAKE_LOG` reads like self-congratulation.
- **Right Scout Brief**: Collect real examples of the prevailing consensus and practitioner pushback so the thesis collides with an actual argument—not a strawman.

---

## 3. Recommended Collision Arc (`essay_outline`)

1. **Cold Open**: `C07_COUNTER_MYTH` or `C05_SHARED_SCAR` — Open inside the specific moment the conventional slogan broke in your hands.
2. **Wrong Turn**: `C01_SCALE_IRONY` — Show the absurd gap between the textbook solution you tried first (`MISTAKE_LOG`) and the real failure.
3. **Reversal**: `C06_MIRROR_PARADOX` + `C03_JUJITSU_FLIP` — Reveal the counter-intuitive constraint or inversion that produced `MEASURED_DELTA`.
4. **Full Circle**: `C08_CHAIN_CALLBACK` — Return to the opening scene with a durable rule the reader can test on their own work tomorrow.
