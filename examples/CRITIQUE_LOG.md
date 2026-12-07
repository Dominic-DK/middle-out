# Adversarial Critique & Repair Log

This log records both Pass 1 (v1.0.0 internal audit) and Pass 2 (v2.0.0 architectural refactor triggered by an external podcast-studio evaluation).

---

## Pass 2 (v2.0.0) — External Dialogue Studio Critique -> Two-Layer Universal Refactor

An independent evaluation comparing `middle-out` v1.0.0 against a two-host informational podcast pipeline identified three structural defects:

1. **[CRITICAL] Roast/sales contamination in the core collision grammar (`C01`-`C08`)**:
   - The old v1.0 catalog mixed roast-only bank-shot jabs ("돌려 치기"), ridicule-leaning scale irony, and sales counter-punch framing into the global core—polluting non-roast lenses (`01-uv-vs-pip-micro` and `02-git-worktree-threads`).
   - **Fix**: Replaced `C01`-`C08` with 7 tone-neutral structural join operators (`J01_PROPORTION_CONTRAST` through `J07_COMPOUND_CALLBACK`).
2. **[CRITICAL] Non-adaptive event emission (`triggers` / roast arsenal UI)**:
   - While Left and Right ledgers switched `allowed_categories` per lens, `collisions.json` emitted roast-flavored `"triggers"` globally with zero category-specific event contract.
   - **Fix**: Introduced category-typed `events` (`LENS_EVENT_TYPES[L1..L6]`) sealed inside `hinge.json["gate_plan"]["allowed_event_types"]`. Foreign event types (e.g., `RICOCHET_JAB` inside `L2` or `L4`) now fail deterministically (`[E_WRONG_CATEGORY_EVENT]`), and `render_atlas.py` adapts headers, tabs, and filter strips dynamically per lens.
3. **[CRITICAL] Multi-speaker dialogue conflated with Roast Comedy (`L2`)**:
   - Informational 2-host podcasts had no clean lens; `L2-cast-roast-talk.md` forced `CONTROVERSY`, `PERSONA_MEME`, and `PHYSICAL_TRAIT`.
   - **Fix**: Separated `L2-dialogue-panel.md` (`dialogue_inquiry` events, `dialogue_script` format, `D_L2_PERSPECTIVE_AND_INQUIRY`, and `D_L2_DIALOGUE_BALANCE` enforcing 30%-70% speaker balance, >=1 `?` per speaker, and fabricated 1st-person experience blocking) from opt-in `L6-comedy-roast.md` (`05-oss-creators-roast`), and added a verified 2-host podcast live example (`03-etag-caching-dialogue`).

### Summary of Dynamic Gate Profiles Across the 5 Live Examples (v2.0.0)

| Example | Lens | Event Domain | Scope | Format | Active Sealed Gates | Final Result |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| `01-uv-vs-pip-micro` | `L4` | `comparative_audit` | `micro` | `exec_brief` | **8 gates** (`S01` off) | `PASS (0 errors)` |
| `02-git-worktree-threads` | `L1` | `positioning` | `standard` | `threads_4p` | **10 gates** (`D_L1_THREAD_LINK_HYGIENE` on) | `PASS (0 errors)` |
| `03-etag-caching-dialogue` | `L2` | `dialogue_inquiry` | `standard` | `dialogue_script` | **10 gates** (`D_L2_DIALOGUE_BALANCE` on) | `PASS (0 errors)` |
| `04-sqlite-wal-essay-micro` | `L5` | `narrative_thesis` | `micro` | `essay_outline` | **7 gates** (`S01` & `F04` off) | `PASS (0 errors)` |
| `05-oss-creators-roast` | `L6` | `roast_stage` | `standard` | `stage_script` | **9 gates** (`D_L6_ENTITY_BALANCE` on) | `PASS (0 errors)` |

---

## Pass 1 (v1.0.0) — Initial Verifier Hardening & Source Repairs (Preserved)

1. Sealed concrete constraints (`cutoff_date`, `forbid_terms`, `redact_terms`, `copy_budget`, `entity_ids`, and in v2.0 `allowed_event_types`) into `seal_sha256` to prevent post-seal weakening.
2. Enforced `draft.md` presence, structured `## [k/N]` blocks, and `> events:` block-to-event traceability.
3. Normalized temporal isolation (`F01`) across `YYYY-MM`, Korean/English month dates, and all downstream files.
4. Repaired primary citations across live examples (verified LWN article for Linus's 2018 LKML apology, SQLite `SQLITE_BUSY_SNAPSHOT` code 517 requiring both `busy_timeout` and `BEGIN IMMEDIATE`, Astral Docker OverlayFS hardlink & `UV_PYTHON_DOWNLOADS=never` traps, and explicit `cp .env` in `git worktree`).
