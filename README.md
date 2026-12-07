# middle-out (v2.0.0)

**English** · [한국어](./README.ko.md)

> **A universal Middle-Out collision research and synthesis skill that starts from a center hinge (product, podcast/panel topic, proposal, build-vs-buy decision, essay thesis, or opt-in roast table), runs conditioned Left × Right backfill, and emits category-typed collision events built on 7 tone-neutral structural join operators (`J01`–`J07`), locked behind dynamic SHA-256 sealed deterministic gates.**

- **Zero external dependencies:** Python 3.9+ standard library only (`scaffold.py`, `verify_middle_out.py`, `render_atlas.py`).
- **Two-layer collision engine (v2.0):** Separates **universal structural join operators (`J01`–`J07`)** from **category-typed event emission (`L1`–`L6`)** so roast/marketing vocabulary never contaminates analytical podcasts, RFCs, or technical audits.
- **100% offline (`file://`) interactive Atlas:** Single self-contained HTML with zero external CDN requests, dynamically adapting column titles, speaker/cast panels, and category event-type filters to the active lens.
- **Compatible runtimes:** Claude Code (`~/.claude/skills`), OpenAI Codex / Antigravity (`~/.agents/skills`), and any `SKILL.md`-compatible agent.
- **License:** MIT

---

## Why v2.0 Separates Structural Joins from Category Events

In v1.0, Left and Right atom categories switched per domain, but Step 2 still emitted roast-flavored `"triggers"` from a single global catalog (`C01`–`C08`, including roast-only `RICOCHET` and marketing `JUJITSU`), and multi-speaker talks were bundled inside a roast lens.

`middle-out` v2.0 fixes both at the schema and verifier level:

1. **7 Tone-Neutral Join Operators (`J01`–`J07`)**: `J01_PROPORTION_CONTRAST`, `J02_CONSTRAINT_ELIMINATION`, `J03_BOUNDARY_REFRAME`, `J04_HIDDEN_CAUSE_LINK`, `J05_SYMMETRIC_DIVERGENCE`, `J06_ASSUMPTION_INVERSION`, `J07_COMPOUND_CALLBACK`.
2. **Category-Typed Event Emission (`collisions.json["events"]`)**: Step 0 seals each lens's `allowed_event_types` directly into `hinge.json["gate_plan"]`. Emitting a foreign event type (such as `RICOCHET_JAB` inside `L2` Dialogue or `L4` Strategy) deterministically fails `[E_WRONG_CATEGORY_EVENT]`.
3. **Clean Separation of `L2` (Dialogue, Podcast & Panel) from `L6` (Opt-In Comedy Roast)**: `L2` introduces `dialogue_script` format with `D_L2_PERSPECTIVE_AND_INQUIRY` and `D_L2_DIALOGUE_BALANCE` (speaker share 30%-70%, reciprocal questions `>= 1` per speaker, and fabricated 1st-person experience guard), while roast categories and events live strictly in `L6`.

| Lens | Domain | `event_domain` | Sealed Emitted Event Types (`allowed_event_types`) |
| :---: | :--- | :--- | :--- |
| **`L1`** | Product Positioning & Launch | `positioning` | `WORKFLOW_GAP_OPEN`, `WORKAROUND_ELIMINATION`, `HIDDEN_TRAP_REVEAL`, `GUARDRAIL_TRUST_BRIDGE`, `PROOF_ACTION_CALLBACK` |
| **`L2`** | Informational Dialogue, Podcast & Panel | `dialogue_inquiry` | `COUNTERINTUITIVE_OPEN`, `LISTENER_QUESTION_BRIDGE`, `PERSPECTIVE_SPLIT`, `CAUSE_MECHANISM_UNPACK`, `BOUNDARY_CHECK`, `SYNTHESIS_CALLBACK` |
| **`L3`** | Internal Proposal & Executive Pitch | `decision_governance` | `STATUS_QUO_COST_OPEN`, `OBJECTION_DEFENSE`, `GUARDRAIL_ASSURANCE`, `EXPLICIT_TRADEOFF`, `ROLLBACK_COMMIT_CLOSE` |
| **`L4`** | Comparative Strategy & Build-vs-Buy | `comparative_audit` | `WORKLOAD_MYTH_CHECK`, `PRIMARY_GAP_DISQUALIFY`, `ARCHITECTURE_CONTRAST`, `CUTLINE_AND_BORROW` |
| **`L5`** | Investigative Essay & Keynote | `narrative_thesis` | `DOGMA_BREAK_OPEN`, `FAILED_HYPOTHESIS_CONFESSION`, `COUNTERINTUITIVE_REVERSAL`, `FULL_CIRCLE_PRINCIPLE` |
| **`L6`** | Comedy Roast & Satire (Opt-In) | `roast_stage` | `TABLE_TENSION_OPEN`, `RICOCHET_JAB`, `PERSONA_GAP_ROAST`, `SELF_DEPRECATION_FLIP`, `CAST_CALLBACK_FINALE` |

---

## 5 Live Verified Examples (`examples/`)

| Example | Lens | Event Domain | Scope | Format | Sealed Gates | Output |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| [`01-uv-vs-pip-micro`](./examples/01-uv-vs-pip-micro/) | `L4` | `comparative_audit` | `micro` | `exec_brief` | **8 gates** | Decision brief + [`atlas.html`](./examples/01-uv-vs-pip-micro/atlas.html) |
| [`02-git-worktree-threads`](./examples/02-git-worktree-threads/) | `L1` | `positioning` | `standard` | `threads_4p` | **10 gates** | 4-part thread + [`atlas.html`](./examples/02-git-worktree-threads/atlas.html) |
| [`03-etag-caching-dialogue`](./examples/03-etag-caching-dialogue/) | `L2` | `dialogue_inquiry` | `standard` | `dialogue_script` | **10 gates** | 2-host technical podcast + [`atlas.html`](./examples/03-etag-caching-dialogue/atlas.html) |
| [`04-sqlite-wal-essay-micro`](./examples/04-sqlite-wal-essay-micro/) | `L5` | `narrative_thesis` | `micro` | `essay_outline` | **7 gates** | 3-beat essay (`include_atlas: false`) |
| [`05-oss-creators-roast`](./examples/05-oss-creators-roast/) | `L6` | `roast_stage` | `standard` | `stage_script` | **9 gates** | Opt-in 3-guest roast + [`atlas.html`](./examples/05-oss-creators-roast/atlas.html) |

---

## Quick Start

```bash
# 1. Scaffold a run with sealed dynamic gates + category allowed_event_types
python3 skills/middle-out/scripts/scaffold.py runs/my-episode --lens L2 --scope standard --title "HTTP ETag & Caching"

# 2. Verify Left & Right input provenance
python3 skills/middle-out/scripts/verify_middle_out.py runs/my-episode --stage inputs

# 3. Render category-aware offline 3-column Atlas and run full verification
python3 skills/middle-out/scripts/render_atlas.py runs/my-episode
python3 skills/middle-out/scripts/verify_middle_out.py runs/my-episode --stage all

# 4. Run full unit test suite (including all 5 live examples)
python3 -m unittest discover -s tests -v
```
