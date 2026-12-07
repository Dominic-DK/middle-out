---
name: middle-out
description: >-
  General-purpose Middle-Out collision research and synthesis engine that starts from a center hinge
  (a product, proposal, panel cast, comparison decision, or thesis), runs conditioned backfill on both
  the Left ledger (primary facts, metrics, scars, constraints, or multi-entity histories) and Right reality
  (target audience irony, failing alternatives, objections, or stage dynamics), and compiles multi-hop
  collisions locked behind a dynamic sealed deterministic gate profile (sized by topic lens x scope tier)
  plus an independent adversarial critic loop and an offline 3-column interactive Atlas.
  Use when the user asks for "middle-out", "left-right collision research", "reverse-engineer research from hinge",
  "hinge research", "bridge product history with audience pain", or in Korean "미들아웃", "좌측 우측 엮기",
  "좌우 충돌 리서치", "역설계 리서치", "경첩 리서치", "리서치 기반 세일즈 설계", "리서치 기반 기획/패널 충돌 설계".
  Not for simple one-shot factual lookup or single-document summarization.
license: MIT
compatibility: Python 3.9+ standard library only (zero third-party pip packages; 100% offline file:// interactive atlas output).
metadata:
  author: Dominic-DK
  version: "1.0.0"
---

# middle-out — Universal Middle-Out Collision Research Engine

Forward research pipelines (`dump sources -> summarize -> answer one query`) excel at retrieval,
but they fail whenever two distinct worlds must collide across a hinge to create leverage:
product launches collapse into dry spec dumps (Left-only) or hollow marketing clichés (Right-only),
and panel/roast writing collapses into one-dimensional wiki trivia.

`middle-out` reverses the direction and mirrors ReelForge's modular director pattern.
**This file is a thin director and router only**: domain mining taxonomies live in `references/lenses/`,
collision vocabulary lives in `references/grammar/collision-mechanics.md`, selection and dynamic gate
rules live in `references/ROUTING.md`, and tone budgets live in `references/voice-and-pacing.md`.
Load **only the single domain lens** assigned at Step 0 to prevent cross-domain rule dilution.

---

## Dynamic Sealed Deterministic Gates (`scripts/verify_middle_out.py`)

Never force a tiny 1-page comparison through the same 12-gate bureaucracy as a flagship launch—and never
let an agent quietly delete failing checks mid-run. Instead, Step 0 compiles a **Dynamic Gate Profile**
from **`lens` (`L1`–`L5`) × `scope` (`micro` | `standard` | `deep`) × `features`** (`cutoff_date`,
`forbid_terms`/`redact_terms`, `format_preset`, `include_atlas`) and stamps a SHA-256 `gate_plan` seal
into `hinge.json`:

- **4 Universal Core Gates (always active)**: `K01_HINGE_AND_SEAL` (anti-tamper seal), `K02_PROVENANCE_LOCK` (zero hallucinated facts), `K03_MULTI_HOP_JOIN` (`bridge`: Left>=1 AND Right>=1; `symmetric_n`: >=2 distinct entities), `K04_ANTI_SLOP_VOICE` (zero AI translationese).
- **1–2 Scope-Scaled Gates**: `S01_COLLISION_AXES` (enabled only in `standard` / `deep`, skipped in `micro` to prevent vanity padding), `S02_MECHANISM_SPREAD` (dynamic trigger & mechanism floors: `micro` 3/2, `standard` 6/3, `deep` 10/4).
- **1–2 Lens-Specific Domain Gates**: e.g., `D_L1_SCAR_OR_CONSTRAINT` & `D_L1_THREAD_LINK_HYGIENE`, `D_L2_ENTITY_BALANCE`, `D_L3_OBJECTION_COVERAGE` & `D_L3_HONEST_TRADEOFF`, `D_L4_PRIMARY_GAP_AUDIT`, `D_L5_SELF_MISTAKE` & `D_L5_CALLBACK_CLOSURE`.
- **0–4 Conditional Feature Gates**: `F01_TEMPORAL_ISOLATION`, `F02_REDACTION_GUARD`, `F03_COPY_BUDGET`, `F04_OFFLINE_ATLAS`.

Typical compiled gate counts scale naturally with the problem: **6–8 gates** for `micro` keywords,
**9–10 gates** for `standard` runs, and **10–12 gates** for `deep` runs.

---

## Execution Pipeline

### Step 0 — Hinge Freeze & Dynamic Gate Seal (`hinge.json`)

Read `references/ROUTING.md` to pick one topology (`bridge` or `symmetric_n`), one domain lens (`L1`–`L5`),
one scope tier (`micro`, `standard`, or `deep`), and one format preset (`threads_4p`, `exec_brief`,
`stage_script`, `cold_email`, `essay_outline`, or `freeform`).

Scaffold the run workspace and seal its dynamic gate plan immediately:

```bash
python3 skills/middle-out/scripts/scaffold.py <run_dir> --lens L4 --scope micro --title "Topic Title" --format exec_brief
```

Fill `hinge.json` (`hinge_statement`, `objective`, `entities` if `symmetric_n`, `cutoff_date`, `forbid_terms`,
`redact_terms`). If you change scope, cutoff, redaction, or atlas flags before mining, re-seal once:

```bash
python3 skills/middle-out/scripts/scaffold.py <run_dir> --re-seal
```

### Step 1 — Conditioned Parallel Backfill (`left_ledger.json` & `right_reality.json`)

Load **only** your assigned lens file (`references/lenses/L*.md`). Never mine in isolation:
give the Left scout the Right target summary and hinge statement, and give the Right scout the Left hinge
summary so both sides mine strictly for **collidable asymmetry** using primary sources.

Verify input provenance before synthesizing:

```bash
python3 skills/middle-out/scripts/verify_middle_out.py <run_dir> --stage inputs
```

### Step 2 — Collision Graph & Arsenal (`collisions.json`)

Load `references/grammar/collision-mechanics.md`. Look up recommended mechanism pairs in `references/ROUTING.md`,
then compile `collision_axes` (required in `standard`/`deep`, optional in `micro`) and multi-hop `triggers`
using `C01`–`C08`. Verify before drafting prose:

```bash
python3 skills/middle-out/scripts/verify_middle_out.py <run_dir> --stage collisions
```

### Step 3 — Surface Draft (`draft.md`) & Offline Atlas (`atlas.html`)

Load `references/voice-and-pacing.md`. Draft `draft.md` using `## [k/N]` blocks when block copy budgets apply.
Render the offline 3-column interactive Atlas (when `F04_OFFLINE_ATLAS` is active or requested) and run full verification:

```bash
python3 skills/middle-out/scripts/render_atlas.py <run_dir>
python3 skills/middle-out/scripts/verify_middle_out.py <run_dir> --stage all
```

### Step 4 — Adversarial Critic & Repair Loop (On Gate Failure or Weak Punch)

If `verify_middle_out.py` fails **or** any hook still reads flat:

1. Dispatch an independent critic pass (separate context, zero praise) checking: (a) source-vs-claim drift, (b) forced or 1D joins, (c) unnatural voice or hidden assumptions.
2. Repair the underlying atoms, collisions, or draft—**never weaken the sealed `gate_plan`**.
3. Re-render `atlas.html` and re-run `verify_middle_out.py` until every active gate reports `PASS` (`exit 0`).

---

## Hard Prohibitions

- Never load multiple domain lenses simultaneously during a single run.
- Never alter or remove gates inside `hinge.json["gate_plan"]` to bypass a failing check (`E_GATE_SEAL_MISMATCH`).
- Never write `draft.md` before `verify_middle_out.py --stage collisions` passes.
- Never cite external CDN scripts, web fonts, or remote stylesheets inside `atlas.html`.
- Never fabricate metrics, URLs, or quotes to fill a missing Left or Right atom.

---

## References — Progressive Loading Schedule

- `references/ROUTING.md` — Topology × Lens × Scope × Dynamic Gate × Mechanism × Copy Budget tables. Load at **Step 0** and **Step 2**.
- `references/lenses/L1-product-positioning.md` — Product launches, developer tools, sales threads (`bridge`). Load at **Step 1** if `L1`.
- `references/lenses/L2-cast-roast-talk.md` — Multi-person roasts, talk shows, panels (`symmetric_n`). Load at **Step 1** if `L2`.
- `references/lenses/L3-proposal-pitch.md` — Internal proposals, executive briefs, pitches (`bridge`). Load at **Step 1** if `L3`.
- `references/lenses/L4-comparative-strategy.md` — Tool/vendor build-vs-buy strategy (`bridge`). Load at **Step 1** if `L4`.
- `references/lenses/L5-narrative-essay.md` — Myth-busting essays, retrospectives, keynotes (`bridge`). Load at **Step 1** if `L5`.
- `references/grammar/collision-mechanics.md` — Canonical 8 collision mechanisms (`C01`–`C08`). Load at **Step 2**.
- `references/voice-and-pacing.md` — Voice rules, pacing ratios, and banned KO/EN AI slop catalog. Load at **Step 3**.
