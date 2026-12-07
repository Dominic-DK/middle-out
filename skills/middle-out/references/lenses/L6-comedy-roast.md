# Lens L6 — Comedy Roast & Satire Table (Opt-In Entertainment Lens)

- **Lens ID**: `L6`
- **Event Domain**: `roast_stage` (`Roast Stage Events`)
- **Default Topology**: `symmetric_n` (`N >= 2` cast members colliding across shared structural axes + stage frame)
- **Default Surface Format**: `stage_script`
- **Scope Boundary**: Use `L6` **only** when the user explicitly requests a comedy roast, satire table, or consent-based comedic clash. Never route informational podcasts, analytical panels, or business briefings here—use `L2` instead.

---

## 1. Allowed Atom Categories (Enforced by `verify_middle_out.py`)

### Left Ledger (`left_ledger.json`) — Set-Conditioned Cast Facts
Every Left atom must include `entity_id` matching an entry in `hinge.json.entities`.
- `METRIC`: Extreme measurable numbers (tenure, audience size, valuations, release timelines, view counts).
- `TRAJECTORY`: Sharp career inflections—pivots, exits, retirements, comebacks, reversals.
- `CONTROVERSY`: Publicly documented incidents, apologies, public debates, or feuds.
- `RELATION`: Verified shared history—past handoffs, overlapping milestones, mutual mentions, or ecosystem ties.
- `PERSONA_MEME`: The documented gap between a public title/persona and actual recorded history.
- `PHYSICAL_TRAIT`: Visible traits or habits usable strictly for symmetric contrast against another cast member—never solo cheap shots.

### Right Reality (`right_reality.json`) — Stage Frame & Room Context
- `STAGE_DYNAMICS`: Format rules (roast order, guest of honor framing, mutual-consent boundaries).
- `AUDIENCE_TENSION`: What the live audience or community already jokes about or feels in the room.
- `ROLE_ASYMMETRY`: Structural imbalance on the dais (e.g., veteran vs newcomer, maintainer vs user).

---

## 2. Allowed Emitted Event Types (`collisions.json["events"]`)

Roast-specific event types are isolated strictly to `L6` and blocked in `L1`–`L5`:
- `TABLE_TENSION_OPEN`: Sets the room's shared multi-guest contrast right out of the gate (`J05_SYMMETRIC_DIVERGENCE` / `J01_PROPORTION_CONTRAST`).
- `RICOCHET_JAB`: Builds on Guest A's record and banks the punchline into Guest B across a shared axis (`J05_SYMMETRIC_DIVERGENCE` / `J01_PROPORTION_CONTRAST`).
- `PERSONA_GAP_ROAST`: Collides a cast member's public persona against documented history and another guest's parallel record (`J06_ASSUMPTION_INVERSION` / `J01_PROPORTION_CONTRAST`).
- `SELF_DEPRECATION_FLIP`: Speaker owns their own recorded reversal and uses it to reframe a peer's contradiction (`J03_BOUNDARY_REFRAME`).
- `CAST_CALLBACK_FINALE`: Recombines planted Left atoms from earlier sets into one compounding closing toast (`J07_COMPOUND_CALLBACK`).

---

## 3. Domain Gate Activated Automatically for `L6`

- **`D_L6_ENTITY_BALANCE`**: Every declared entity must have `>= min_entity_atoms` Left atoms and must be joined in multi-entity events (`>= 2` distinct entities per event, zero 1D solo insults `[E_ONE_DIMENSIONAL]`).
