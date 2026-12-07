---
name: middle-out
description: >-
  General-purpose Middle-Out collision research and synthesis engine (v2.0) that starts from a center hinge
  (a product, dialogue/podcast topic, proposal, comparison decision, thesis, or opt-in roast table), runs
  conditioned backfill on both the Left ledger (primary facts, metrics, mechanisms, scars, constraints) and
  Right reality (audience assumptions, listener questions, perspective splits, failing alternatives, objections),
  and emits category-typed collision events built on 7 tone-neutral structural join operators (J01-J07),
  locked behind a dynamic sealed deterministic gate profile (lens L1-L6 x scope tier) plus an offline 3-column
  interactive Atlas.
  Use when the user asks for "middle-out", "left-right collision research", "reverse-engineer research from hinge",
  "hinge research", "bridge product history with audience pain", or in Korean "미들아웃", "좌측 우측 엮기",
  "좌우 충돌 리서치", "역설계 리서치", "경첩 리서치", "리서치 기반 세일즈 설계", "리서치 기반 대담/패널 기획".
  Not for simple one-shot factual lookup or single-document summarization.
license: MIT
compatibility: Python 3.9+ standard library only (zero third-party pip packages; 100% offline file:// interactive atlas output).
metadata:
  author: Dominic-DK
  version: "2.0.0"
---

# middle-out (v2.0) — Universal Middle-Out Collision Research Engine

Forward research pipelines (`dump sources -> summarize -> answer one query`) excel at retrieval,
but fail whenever two distinct worlds must collide across a hinge to create insight, dialogue tension,
or decision clarity: product launches collapse into spec dumps (Left-only) or hollow clichés (Right-only),
and podcasts/panels collapse into one-sided monologues instead of structured inquiry.

`middle-out` v2.0 separates **how facts structurally join** from **what category-specific events are emitted**:
- **Layer 1 — Tone-Neutral Structural Join Operators (`J01`–`J07`)**: Shared logical joins (`PROPORTION_CONTRAST`, `CONSTRAINT_ELIMINATION`, `BOUNDARY_REFRAME`, `HIDDEN_CAUSE_LINK`, `SYMMETRIC_DIVERGENCE`, `ASSUMPTION_INVERSION`, `COMPOUND_CALLBACK`) with zero roast or ad-copy bias.
- **Layer 2 — Category-Typed Event Emission (`LENS_EVENT_TYPES[L1..L6]`)**: Just as Left/Right atom categories switch by lens, `collisions.json["events"]` emits domain-specific `event_type`s sealed into `hinge.json["gate_plan"]` at Step 0. Roast-only events (`RICOCHET_JAB`, `PERSONA_GAP_ROAST`) are strictly quarantined inside `L6` and deterministically blocked (`[E_WRONG_CATEGORY_EVENT]`) in `L1`–`L5`.

**This file is a thin director and router only**: domain mining + event catalogs live in `references/lenses/L1..L6`,
neutral join operators live in `references/grammar/collision-mechanics.md`, routing and dynamic gate rules live in
`references/ROUTING.md`, and voice/block contracts live in `references/voice-and-pacing.md`.
Load **only the single domain lens** assigned at Step 0 to prevent cross-domain rule dilution.

---

## Dynamic Sealed Deterministic Gates (`scripts/verify_middle_out.py`)

Step 0 compiles a **Dynamic Gate Profile** from **`lens` (`L1`–`L6`) × `scope` (`micro` | `standard` | `deep`) × `features`**
(`cutoff_date`, `forbid_terms`/`redact_terms`, `format_preset`, `include_atlas`) and stamps a SHA-256 `gate_plan` seal
(including `allowed_event_types` and `event_domain`) into `hinge.json`:

- **4 Universal Core Gates (always active)**: `K01_HINGE_AND_SEAL` (anti-tamper seal), `K02_PROVENANCE_LOCK` (zero hallucinated facts), `K03_MULTI_HOP_JOIN` (Left×Right or >=2 entities + category-typed `event_type` lock + `draft.md` `> events:` traceability), `K04_ANTI_SLOP_VOICE`.
- **1-2 Scope-Scaled Gates**: `S01_COLLISION_AXES` (`standard`/`deep` only), `S02_EVENT_AND_JOIN_SPREAD` (dynamic floors for event count, distinct `J01`–`J07` join operators, and distinct category `event_type`s: `micro` 3/2/2, `standard` 6/3/3, `deep` 10/4/4).
- **1-2 Lens-Specific Domain Gates**:
  - `L1`: `D_L1_SCAR_OR_CONSTRAINT`, `D_L1_THREAD_LINK_HYGIENE` (`threads_4p`)
  - `L2` (Non-Roast Dialogue/Podcast/Panel): `D_L2_PERSPECTIVE_AND_INQUIRY`, `D_L2_DIALOGUE_BALANCE` (speaker share 30%-70%, >=1 `?` per speaker, fabricated 1st-person experience block)
  - `L3`: `D_L3_OBJECTION_COVERAGE`, `D_L3_HONEST_TRADEOFF`
  - `L4`: `D_L4_PRIMARY_GAP_AUDIT`
  - `L5`: `D_L5_SELF_MISTAKE`, `D_L5_CALLBACK_CLOSURE`
  - `L6` (Opt-In Comedy Roast): `D_L6_ENTITY_BALANCE`
- **0-4 Conditional Feature Gates**: `F01_TEMPORAL_ISOLATION`, `F02_REDACTION_GUARD`, `F03_COPY_BUDGET`, `F04_OFFLINE_ATLAS`.

---

## Execution Pipeline

### Step 0 — Hinge Freeze & Dynamic Gate Seal (`hinge.json`)

Read `references/ROUTING.md` to pick one topology (`bridge` or `symmetric_n`), one domain lens (`L1`–`L6`),
one scope tier (`micro`, `standard`, or `deep`), and one format preset (`threads_4p`, `dialogue_script`,
`exec_brief`, `stage_script`, `cold_email`, `essay_outline`, or `freeform`).

Scaffold the run workspace and seal its dynamic gate plan + `allowed_event_types` immediately:

```bash
python3 skills/middle-out/scripts/scaffold.py <run_dir> --lens L2 --scope standard --title "Topic Title"
```

Fill `hinge.json` (`hinge_statement`, `objective`, `entities`, `cutoff_date`, `forbid_terms`, `redact_terms`).
If you modify constraints before mining, re-seal once:

```bash
python3 skills/middle-out/scripts/scaffold.py <run_dir> --re-seal
```

### Step 1 — Conditioned Parallel Backfill (`left_ledger.json` & `right_reality.json`)

Load **only** your assigned lens file (`references/lenses/L*.md`). Give the Left scout the Right target summary
and hinge statement, and give the Right scout the Left hinge summary so both sides mine for collidable asymmetry
from primary sources. Verify provenance before synthesizing:

```bash
python3 skills/middle-out/scripts/verify_middle_out.py <run_dir> --stage inputs
```

### Step 2 — Category-Typed Event Emission (`collisions.json`)

Load `references/grammar/collision-mechanics.md`. Compile `collision_axes` (`standard`/`deep`) and `events`
binding each event to one **category-allowed `event_type`** and one **neutral `join_operator` (`J01`–`J07`)**.
Verify before drafting prose:

```bash
python3 skills/middle-out/scripts/verify_middle_out.py <run_dir> --stage collisions
```

### Step 3 — Surface Draft (`draft.md`) & Category-Aware Offline Atlas (`atlas.html`)

Load `references/voice-and-pacing.md`. Draft `draft.md` using `## [k/N]` blocks with `> events: E01, ...` traceability lines
(and `[speaker_id]: ...` dialogue lines when `format_preset == "dialogue_script"`).
Render the offline 3-column Atlas and run full verification:

```bash
python3 skills/middle-out/scripts/render_atlas.py <run_dir>
python3 skills/middle-out/scripts/verify_middle_out.py <run_dir> --stage all
```

### Step 4 — Adversarial Critic & Repair Loop

If `verify_middle_out.py` fails **or** any beat reads flat:
1. Dispatch an independent critic pass (separate context, zero praise) checking: (a) source-vs-claim drift, (b) weak or 1D joins, (c) unnatural voice or hidden assumptions.
2. Repair the underlying atoms, emitted events, or draft—**never weaken the sealed `gate_plan`**.
3. Re-render `atlas.html` and re-run `verify_middle_out.py` until every active gate reports `PASS` (`exit 0`).

---

## Hard Prohibitions

- Never load multiple domain lenses simultaneously during a single run.
- Never emit foreign or roast-only event types (`RICOCHET_JAB`, etc.) outside `L6` (`[E_WRONG_CATEGORY_EVENT]`).
- Never alter or remove gates or `allowed_event_types` inside `hinge.json["gate_plan"]` (`[E_GATE_SEAL_MISMATCH]`).
