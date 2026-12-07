# Lens L2 — Multi-Entity Cast, Roasts, Talk Shows & Panel Tables

- **Lens ID**: `L2`
- **Default Topology**: `symmetric_n` (N >= 2 entities colliding across shared structural axes + stage frame)
- **Primary Outputs**: Multi-hop trigger arsenal, stage scripts (`stage_script`), moderator cross-fire question decks, negotiation briefings

---

## 1. Allowed Atom Categories (Enforced by `verify_middle_out.py`)

### Left Ledger (`left_ledger.json`) — Set-Conditioned Entity Histories
Every Left atom must include `entity_id` matching an entry in `hinge.json.entities`.
- `METRIC`: Extreme measurable numbers (revenue, audience size, tenure, rank, valuations, view counts, physical dimensions).
- `TRAJECTORY`: Sharp inflections—pivots, exits, comebacks, departures, geographic or career reversals.
- `CONTROVERSY`: Publicly documented incidents, lawsuits, viral slip-ups, apologies, or feuds.
- `RELATION`: Verified shared history—past collabs, shared mentors, overlapping events, mutual mentions, or rivalries.
- `PERSONA_MEME`: The gap between a self-claimed title ("legend", "bootstrap purist", "discipline guru") and documented reality.
- `PHYSICAL_TRAIT`: Visible traits or habits usable strictly for symmetric contrast against another entity—never solo cheap shots.

### Right Reality (`right_reality.json`) — Stage Frame & Audience Context
- `STAGE_DYNAMICS`: Format rules (roast order, surprise guest slot, mutual-consent boundaries, sponsor/host immunity breaks).
- `AUDIENCE_TENSION`: What the live crowd or core community already whispers about but polite shows avoid.
- `ROLE_ASYMMETRY`: Structural imbalance on the dais (e.g., investor vs founder, host vs guest of honor, veteran vs newcomer).

---

## 2. Conditioned Scout Instructions

- Always give every scout **the entire entity roster and disambiguation hints** (`name`, `role`, `disambiguation_hint`), never just their assigned 2–3 people.
- Enforce `cutoff_date` and `forbid_terms` strictly when reconstructing historical events or blind benchmarks.
- Reject solo 1D biography summaries; keep only facts that form a quantitative contrast, trajectory mirror, or shared edge with at least one other entity at the table.

---

## 3. Recommended Collision Arc (`stage_script`)

1. **Host Opening**: `C01_SCALE_IRONY` + `C06_MIRROR_PARADOX` to establish the whole table's absurd contrasts at once.
2. **Mid-Order Crossfire**: `C04_RICOCHET` (praise A to hit B) and `C05_SHARED_SCAR` (expose shared overlapping history).
3. **Counter-Punch / Flip**: `C03_JUJITSU_FLIP` (speaker turns their own weakness into ammo against a bigger hypocrite at the table).
4. **Finale / Guest of Honor**: `C08_CHAIN_CALLBACK` recombining planted Left atoms from earlier sets into one compounding closer.
