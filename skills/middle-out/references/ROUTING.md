# ROUTING — Topology, Lens, Scope, Dynamic Gates & Copy Budget Contract

This file is the single routing source of truth for `middle-out`.
At Step 0, pick **1 Topology**, **1 Domain Lens (`L1`–`L5`)**, and **1 Scope Tier (`micro` | `standard` | `deep`)**.
`scaffold.py` compiles and seals the exact deterministic gate subset into `hinge.json["gate_plan"]`.

---

## §0. Topology Selection (`bridge` vs `symmetric_n`)

| Topology | Structural Shape | When to Choose | Mandatory `K03` Join Contract |
| :--- | :--- | :--- | :--- |
| **`bridge`** | Asymmetric 2-sided hinge (`Left Supply/History` × `Hinge` × `Right Target/Reality`) | Product positioning, sales threads, internal proposals, tool comparisons, essays/keynotes | Every trigger cites `>= 1` Left atom (`L*`) **AND** `>= 1` Right atom (`R*`) |
| **`symmetric_n`** | Symmetric multi-entity graph (`N >= 2` entities colliding across shared axes + stage frame) | Comedy roasts, YouTube collabs, panel debates, multi-party briefings | Every trigger cites `>= 2` atoms spanning `>= 2` distinct `entity_id`s |

---

## §1. Scope Tier -> Dynamic Gate Count & Thresholds

Choose the smallest scope that honestly fits the topic so small keywords stay tight without vanity padding.

| Scope Tier | Use For | Bridge Min Atoms (L / R) | Symmetric Min Atoms / Entity | Min Triggers / Mechanisms | `S01_COLLISION_AXES` | Default `F04_OFFLINE_ATLAS` | Typical Active Gates |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`micro`** | Small keyword decision, short memo, 1-shot pitch, mini essay | 3 / 3 (2 cats) | 2 / entity (Right >= 1) | 3 / 2 | Off (`0`) | Optional (`--include-atlas`) | **6–8 gates** |
| **`standard`** | 4-part thread, 3–5 person panel/roast, 1-page exec brief | 5 / 5 (3 cats) | 3 / entity (Right >= 2) | 6 / 3 | On (`>= 3` axes) | On | **9–10 gates** |
| **`deep`** | Flagship launch, 6–8 person full show, org-wide RFC audit | 8 / 8 (4/3 cats) | 4 / entity (Right >= 3) | 10 / 4 | On (`>= 4` axes) | On | **10–12 gates** |

---

## §2. Topic -> Domain Lens & Dynamic Domain Gates (Load Only 1 Lens)

| Lens ID | File | Default Topology | Domain-Specific Gates Activated Automatically |
| :--- | :--- | :--- | :--- |
| **`L1`** | `lenses/L1-product-positioning.md` | `bridge` | `D_L1_SCAR_OR_CONSTRAINT` (always) · `D_L1_THREAD_LINK_HYGIENE` (if `threads_4p`) |
| **`L2`** | `lenses/L2-cast-roast-talk.md` | `symmetric_n` | `D_L2_ENTITY_BALANCE` (all entities mined + joined in triggers) |
| **`L3`** | `lenses/L3-proposal-pitch.md` | `bridge` | `D_L3_OBJECTION_COVERAGE` (every Right `OBJECTION` defended) · `D_L3_HONEST_TRADEOFF` (`standard`/`deep`) |
| **`L4`** | `lenses/L4-comparative-strategy.md` | `bridge` | `D_L4_PRIMARY_GAP_AUDIT` (`DOC_CODE_GAP` / `LICENSE_TRAP` / `FAILURE_CASE` joined) |
| **`L5`** | `lenses/L5-narrative-essay.md` | `bridge` | `D_L5_SELF_MISTAKE` (Left `MISTAKE_LOG` joined) · `D_L5_CALLBACK_CLOSURE` (`standard`/`deep`) |

Conditional feature gates added automatically whenever configured in `hinge.json`:
- `cutoff_date` non-empty -> `F01_TEMPORAL_ISOLATION`
- `forbid_terms` or `redact_terms` non-empty -> `F02_REDACTION_GUARD`
- `format_preset != "freeform"` -> `F03_COPY_BUDGET`
- `include_atlas == true` -> `F04_OFFLINE_ATLAS`

---

## §3. Lens × Narrative Slot -> Mechanism Routing (`C01`–`C08`)

| Lens | Opening Hook | Core Proof / Turn | Objection / Alternative Kill | Payoff / Closing | Overuse Guard |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`L1` Product** | `C01_SCALE_IRONY`, `C05_SHARED_SCAR` | `C02_ELIMINATION_LOCK`, `C07_COUNTER_MYTH` | `C03_JUJITSU_FLIP`, `C04_RICOCHET` | `C08_CHAIN_CALLBACK`, `C03_JUJITSU_FLIP` | Cap `C04_RICOCHET` competitor jabs at <= 2 |
| **`L2` Cast/Panel** | `C01_SCALE_IRONY`, `C06_MIRROR_PARADOX` | `C04_RICOCHET`, `C05_SHARED_SCAR` | `C03_JUJITSU_FLIP`, `C07_COUNTER_MYTH` | `C08_CHAIN_CALLBACK` | Zero single-entity insults (`E_ONE_DIMENSIONAL`) |
| **`L3` Proposal** | `C01_SCALE_IRONY`, `C07_COUNTER_MYTH` | `C02_ELIMINATION_LOCK` | `C03_JUJITSU_FLIP`, `C05_SHARED_SCAR` | `C08_CHAIN_CALLBACK` | Avoid snarky `C04_RICOCHET` in exec memos |
| **`L4` Strategy** | `C07_COUNTER_MYTH`, `C01_SCALE_IRONY` | `C02_ELIMINATION_LOCK`, `C06_MIRROR_PARADOX` | `C05_SHARED_SCAR`, `C03_JUJITSU_FLIP` | `C08_CHAIN_CALLBACK` | Every kill must cite primary gap/trap |
| **`L5` Essay** | `C07_COUNTER_MYTH`, `C05_SHARED_SCAR` | `C06_MIRROR_PARADOX`, `C01_SCALE_IRONY` | `C03_JUJITSU_FLIP`, `C02_ELIMINATION_LOCK` | `C08_CHAIN_CALLBACK` | Must join a genuine Left `MISTAKE_LOG` |

---

## §4. Surface Format Presets & Copy Budgets (`F03_COPY_BUDGET`)

| Format Preset | Typical Structure in `draft.md` | `hook_min_chars` | `hook_max_chars` | `block_max_chars` | Notes |
| :--- | :--- | ---: | ---: | ---: | :--- |
| **`threads_4p`** | 4 blocks (`## [1/4]` .. `## [4/4]`) | 60 | 420 | 500 | Links allowed in final block only (`D_L1_THREAD_LINK_HYGIENE`) |
| **`cold_email`** | 1–3 blocks | 60 | 420 | 1100 | Prove relevance in first 2 lines |
| **`exec_brief`** | 3–5 blocks | 70 | 460 | 900 | Lead with status-quo cost vs measured delta |
| **`stage_script`** | Host intro + per-speaker sets | 80 | 520 | 1400 | Include delivery cues and callbacks |
| **`essay_outline`** | 3–6 narrative beats | 70 | 480 | 1200 | Loop final beat back to opening scene |
| **`freeform`** | Custom blocks (`F03` off) | 50 | 600 | 2000 | No automatic block-length gate |

---

## §5. Canonical Allowed Atom Categories (Mirrored by `verify_middle_out.py`)

- **`L1`**: Left `{ORIGIN_SPARK, METRIC, SCAR, CONSTRAINT, MECHANISM}` | Right `{DAILY_IRONY, ALT_FAILURE, HIDDEN_ANXIETY, VERNACULAR}`
- **`L2`**: Left `{METRIC, TRAJECTORY, CONTROVERSY, RELATION, PERSONA_MEME, PHYSICAL_TRAIT}` | Right `{STAGE_DYNAMICS, AUDIENCE_TENSION, ROLE_ASYMMETRY}`
- **`L3`**: Left `{PILOT_METRIC, UNIT_ECONOMICS, SAFETY_GUARD, TRADEOFF}` | Right `{DECISION_KPI, STATUS_QUO_COST, OBJECTION, ORG_CONSTRAINT}`
- **`L4`**: Left `{WORKLOAD_REALITY, BOTTLENECK_DATA, OPS_CEILING, MUST_KEEP}` | Right `{VENDOR_REALITY, DOC_CODE_GAP, LICENSE_TRAP, FAILURE_CASE}`
- **`L5`**: Left `{TURNING_POINT, MISTAKE_LOG, MEASURED_DELTA, ARTIFACT_DETAIL}` | Right `{CONVENTIONAL_MYTH, SILENT_FATIGUE, SHIFTING_TIDE}`
