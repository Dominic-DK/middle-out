# ROUTING — Topology, Lens (`L1`–`L6`), Scope, Category Event Emission & Copy Budget Contract

This file is the single routing source of truth for `middle-out` v2.0.
At Step 0, pick **1 Topology**, **1 Domain Lens (`L1`–`L6`)**, and **1 Scope Tier (`micro` | `standard` | `deep`)**.
`scaffold.py` compiles and seals both the exact deterministic gate subset **and** the category's `allowed_event_types` into `hinge.json["gate_plan"]`.

---

## §0. Topology Selection (`bridge` vs `symmetric_n`)

| Topology | Structural Shape | When to Choose | Mandatory `K03` Join Contract |
| :--- | :--- | :--- | :--- |
| **`bridge`** | Asymmetric 2-sided hinge (`Left Supply/Fact` × `Hinge` × `Right Target/Listener/Audit`) | Product positioning (`L1`), informational 2-host podcasts & analytical dialogues (`L2`), internal proposals (`L3`), tool comparisons (`L4`), essays (`L5`) | Every emitted event cites `>= 1` Left atom (`L*`) **AND** `>= 1` Right atom (`R*`) |
| **`symmetric_n`** | Symmetric multi-entity graph (`N >= 2` entities colliding across shared axes + room frame) | Multi-panelist debates with per-speaker corpora (`L2` override), opt-in comedy roasts (`L6`), multi-party briefings | Every emitted event cites `>= 2` atoms spanning `>= 2` distinct `entity_id`s + at least 1 Right context atom bound across the run |

---

## §1. Scope Tier -> Dynamic Gate Count & Thresholds

Choose the smallest scope that honestly fits the topic so small keywords stay tight without padding.

| Scope Tier | Use For | Bridge Min Atoms (L / R) | Symmetric Min Atoms / Entity | Min Events / Join Ops / Event Types | `S01_COLLISION_AXES` | Default `F04_OFFLINE_ATLAS` | Typical Active Gates |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`micro`** | Small keyword decision, short memo, mini essay | 3 / 3 (2 cats) | 2 / entity (Right >= 1) | 3 / 2 / 2 | Off (`0`) | Optional (`--include-atlas`) | **6-8 gates** |
| **`standard`** | 4-part thread, 2-host podcast episode, 3-5 person panel/roast, 1-page exec brief | 5 / 5 (3 cats) | 3 / entity (Right >= 2) | 6 / 3 / 3 | On (`>= 3` axes) | On | **9-11 gates** |
| **`deep`** | Flagship launch, full show, org-wide RFC audit | 8 / 8 (4/3 cats) | 4 / entity (Right >= 3) | 10 / 4 / 4 | On (`>= 4` axes) | On | **10-12 gates** |

---

## §2. Topic -> Domain Lens, Event Domain & Dynamic Domain Gates (Load Only 1 Lens)

| Lens ID | File | Default Topology & Format | `event_domain` | Domain-Specific Gates Activated Automatically |
| :--- | :--- | :--- | :--- | :--- |
| **`L1`** | `lenses/L1-product-positioning.md` | `bridge` · `threads_4p` | `positioning` | `D_L1_SCAR_OR_CONSTRAINT` · `D_L1_THREAD_LINK_HYGIENE` (if `threads_4p`) |
| **`L2`** | `lenses/L2-dialogue-panel.md` | `bridge` · `dialogue_script` | `dialogue_inquiry` | `D_L2_PERSPECTIVE_AND_INQUIRY` · `D_L2_DIALOGUE_BALANCE` (if `dialogue_script` or >=2 speakers) |
| **`L3`** | `lenses/L3-proposal-pitch.md` | `bridge` · `exec_brief` | `decision_governance` | `D_L3_OBJECTION_COVERAGE` · `D_L3_HONEST_TRADEOFF` (`standard`/`deep`) |
| **`L4`** | `lenses/L4-comparative-strategy.md` | `bridge` · `exec_brief` | `comparative_audit` | `D_L4_PRIMARY_GAP_AUDIT` |
| **`L5`** | `lenses/L5-narrative-essay.md` | `bridge` · `essay_outline` | `narrative_thesis` | `D_L5_SELF_MISTAKE` · `D_L5_CALLBACK_CLOSURE` (`standard`/`deep`) |
| **`L6`** | `lenses/L6-comedy-roast.md` | `symmetric_n` · `stage_script` | `roast_stage` | `D_L6_ENTITY_BALANCE` (opt-in roast/satire only) |

Conditional feature gates added automatically whenever configured in `hinge.json`:
- `cutoff_date` non-empty -> `F01_TEMPORAL_ISOLATION`
- `forbid_terms` or `redact_terms` non-empty -> `F02_REDACTION_GUARD`
- `format_preset != "freeform"` -> `F03_COPY_BUDGET`
- `include_atlas == true` -> `F04_OFFLINE_ATLAS`

---

## §3. Category-Typed Event Emission (`allowed_event_types`) × Neutral Join Operators (`J01`–`J07`)

Every lens seals its own `allowed_event_types` list into `hinge.json["gate_plan"]`. Emitting a foreign event type fails `K03_MULTI_HOP_JOIN` (`[E_WRONG_CATEGORY_EVENT]`).

| Lens | Allowed Emitted Event Types (`event_type`) | Typical Neutral Join Operators (`J01`–`J07`) |
| :--- | :--- | :--- |
| **`L1` Product** | `WORKFLOW_GAP_OPEN`, `WORKAROUND_ELIMINATION`, `HIDDEN_TRAP_REVEAL`, `GUARDRAIL_TRUST_BRIDGE`, `PROOF_ACTION_CALLBACK` | `J01`, `J02`, `J03`, `J04`, `J05`, `J07` |
| **`L2` Dialogue/Panel** | `COUNTERINTUITIVE_OPEN`, `LISTENER_QUESTION_BRIDGE`, `PERSPECTIVE_SPLIT`, `CAUSE_MECHANISM_UNPACK`, `BOUNDARY_CHECK`, `SYNTHESIS_CALLBACK` | `J06`, `J04`, `J05`, `J03`, `J02`, `J07` |
| **`L3` Proposal** | `STATUS_QUO_COST_OPEN`, `OBJECTION_DEFENSE`, `GUARDRAIL_ASSURANCE`, `EXPLICIT_TRADEOFF`, `ROLLBACK_COMMIT_CLOSE` | `J01`, `J02`, `J03`, `J06`, `J07` |
| **`L4` Strategy** | `WORKLOAD_MYTH_CHECK`, `PRIMARY_GAP_DISQUALIFY`, `ARCHITECTURE_CONTRAST`, `CUTLINE_AND_BORROW` | `J06`, `J02`, `J05`, `J03`, `J07` |
| **`L5` Essay** | `DOGMA_BREAK_OPEN`, `FAILED_HYPOTHESIS_CONFESSION`, `COUNTERINTUITIVE_REVERSAL`, `FULL_CIRCLE_PRINCIPLE` | `J06`, `J04`, `J05`, `J02`, `J07` |
| **`L6` Roast (Opt-In)** | `TABLE_TENSION_OPEN`, `RICOCHET_JAB`, `PERSONA_GAP_ROAST`, `SELF_DEPRECATION_FLIP`, `CAST_CALLBACK_FINALE` | `J05`, `J01`, `J06`, `J03`, `J07` |

---

## §4. Surface Format Presets & Copy Budgets (`F03_COPY_BUDGET`)

| Format Preset | Typical Structure in `draft.md` | `beat_min_chars` | `beat_max_chars` | `block_max_chars` | Notes |
| :--- | :--- | ---: | ---: | ---: | :--- |
| **`threads_4p`** | 4 blocks (`## [1/4]` .. `## [4/4]`) with `> events: E..` | 60 | 420 | 500 | Links allowed in final block only (`D_L1_THREAD_LINK_HYGIENE`) |
| **`cold_email`** | 1-3 blocks with `> events: E..` | 60 | 420 | 1100 | Prove relevance in first 2 lines |
| **`exec_brief`** | 3-5 blocks with `> events: E..` | 70 | 460 | 900 | Lead with workload/status-quo delta |
| **`dialogue_script`** | 3-5 scenes with `> events: E..` and `[speaker_id]: ...` turns | 60 | 480 | 1300 | Balanced speaker share (30%-70%) + >=1 `?` per speaker (`D_L2_DIALOGUE_BALANCE`) |
| **`stage_script`** | Host intro + per-speaker sets with `> events: E..` | 80 | 520 | 1400 | Include delivery cues and callbacks |
| **`essay_outline`** | 3-6 narrative beats with `> events: E..` | 70 | 480 | 1200 | Loop final beat back to opening scene |
| **`freeform`** | Custom blocks (`F03` off) | 50 | 600 | 2000 | No automatic block-length gate |

---

## §5. Canonical Allowed Atom Categories (Mirrored by `verify_middle_out.py`)

- **`L1`**: Left `{ORIGIN_SPARK, METRIC, SCAR, CONSTRAINT, MECHANISM}` | Right `{DAILY_IRONY, ALT_FAILURE, HIDDEN_ANXIETY, VERNACULAR}`
- **`L2`**: Left `{PRIMARY_FACT, MECHANISM_DETAIL, EMPIRICAL_DELTA, BOUNDARY_CASE, HISTORICAL_CONTEXT}` | Right `{COMMON_ASSUMPTION, LISTENER_QUESTION, INTERPRETIVE_SPLIT, PRACTICAL_DILEMMA}`
- **`L3`**: Left `{PILOT_METRIC, UNIT_ECONOMICS, SAFETY_GUARD, TRADEOFF}` | Right `{DECISION_KPI, STATUS_QUO_COST, OBJECTION, ORG_CONSTRAINT}`
- **`L4`**: Left `{WORKLOAD_REALITY, BOTTLENECK_DATA, OPS_CEILING, MUST_KEEP}` | Right `{VENDOR_REALITY, DOC_CODE_GAP, LICENSE_TRAP, FAILURE_CASE}`
- **`L5`**: Left `{TURNING_POINT, MISTAKE_LOG, MEASURED_DELTA, ARTIFACT_DETAIL}` | Right `{CONVENTIONAL_MYTH, SILENT_FATIGUE, SHIFTING_TIDE}`
- **`L6`**: Left `{METRIC, TRAJECTORY, CONTROVERSY, RELATION, PERSONA_MEME, PHYSICAL_TRAIT}` | Right `{STAGE_DYNAMICS, AUDIENCE_TENSION, ROLE_ASYMMETRY}`
