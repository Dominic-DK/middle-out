# Adversarial Critique & Repair Log (Live Examples + Verifier Hardening)

This log records the real adversarial critique pass run by an independent read-only auditor against the initial `middle-out` verifier (`verify_middle_out.py`) and all four live examples (`01`–`04`), followed by the exact repairs and final re-verification results.

---

## Summary of Dynamic Gate Profiles Across the 4 Live Examples

| Example | Lens | Scope | Topology | Format | Active Sealed Gates | Final Result |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `01-uv-vs-pip-micro` | `L4` | `micro` | `bridge` | `exec_brief` (`include_atlas: true`) | **8 gates** (`S01` off) | `PASS (0 errors)` |
| `02-git-worktree-threads` | `L1` | `standard` | `bridge` | `threads_4p` | **10 gates** (`D_L1_THREAD_LINK_HYGIENE` on) | `PASS (0 errors)` |
| `03-oss-creators-roast` | `L2` | `standard` | `symmetric_n` | `stage_script` | **9 gates** (`D_L2_ENTITY_BALANCE` on) | `PASS (0 errors)` |
| `04-sqlite-wal-essay-micro` | `L5` | `micro` | `bridge` | `essay_outline` (`include_atlas: false`) | **7 gates** (`S01` & `F04` off) | `PASS (0 errors)` |

---

## Pass 1 Adversarial Findings -> Repairs Verified in Pass 2

### A. Verifier Hardening (`skills/middle-out/scripts/verify_middle_out.py`)
1. **[CRITICAL] Seal bypass loophole**: `seal_sha256` originally hashed only boolean flags (`has_cutoff`, `has_redaction`), leaving `cutoff_date`, `forbid_terms`, `redact_terms`, `copy_budget`, and `entity_ids` mutable after sealing. **Fix**: Included all concrete constraint values in `seal_material` so post-seal weakening immediately triggers `[E_GATE_SEAL_MISMATCH]`.
2. **[CRITICAL] Silent bypass on missing/unstructured `draft.md`**: `stage="all"` silently passed when `draft.md` was absent or omitted `## [k/N]` blocks, and skipped all `>` quote lines. **Fix**: Made `draft.md` mandatory at `stage="all"`, required `## [k/N]` blocks for structured formats (`[E_MISSING_BLOCKS]`, `[E_THREAD_STRUCTURE]`), scanned draft preambles for early URLs, and excluded only `> triggers:` metadata lines.
3. **[CRITICAL] Temporal isolation bugs (`F01`)**: Originally scanned only ledgers, false-flagged same-month `"YYYY-MM"` atoms against `"YYYY-MM"` cutoffs, and missed year-only / English-month / Korean-month dates. **Fix**: Normalized `YYYY-MM` cutoff upper bounds to `YYYY-MM-31`, expanded date patterns (`YYYY-MM-DD`, `YYYY년 M월`, `Month YYYY`, year-only `date_or_era`), and scanned `collisions.json`, `draft.md`, and `atlas.html`.
4. **[MAJOR] Provenance, `symmetric_n`, `axis_id`, `F02`, `F04` gaps**: Added `https?://` validation and mandatory `source_url` for `confidence="high"` atoms; added `symmetric_n` category diversity, stage-atom binding, and topology-bound entity balance checks; enforced `axis_id` binding when `S01` is active; added `hinge.json` redaction scanning; expanded `F04` external asset checks (`img`, `iframe`, protocol-relative `//`, CSS `url(...)`) and full Left/Right/Trigger atom parity checks.

### B. Live Example Repairs (`examples/01..04`)
1. **`03-oss-creators-roast` ([CRITICAL] Hallucinated LKML Message-ID + timeline/fact drift)**:
   - Replaced hallucinated `lore.kernel.org` Message-ID in `L02` with verified canonical archive `https://lwn.net/Articles/764901/`.
   - Replaced padded shared-timeline atom `L09` with Ryan Dahl's verified January 2012 handoff of Node.js to `npm` creator Isaac Z. Schlueter.
   - Corrected `AX01` "90-day" vs "4-month" mismatch (`106` days across June–September 2018), fixed Git maintainership (Junio Hamano) and progressive Deno npm history (1.25+ through 2.0), aligned `T05` with Python packaging (`R02`), and rewrote `draft.md` as a live stage script instead of copying hooks verbatim.
2. **`04-sqlite-wal-essay-micro` ([CRITICAL] Fabricated 1st-person anecdote + [MAJOR] `OR` vs `AND` lock bug)**:
   - Removed fabricated 1st-person claim ("저도 첫날 맞았습니다") and grounded `L01` in SQLite's documented `SQLITE_BUSY_SNAPSHOT` (code 517) upgrade failure (`sqlite.org/rescode.html#busy_snapshot`).
   - Fixed technical error: avoiding snapshot-upgrade failure requires **both** `PRAGMA busy_timeout` **and** `BEGIN IMMEDIATE` (under `BEGIN DEFERRED`, stale snapshot upgrades bypass `busy_timeout` at `0ms`).
   - Corrected `T03` mechanism from `C03_JUJITSU_FLIP` to `C02_ELIMINATION_LOCK`, aligned early-user scale wording across `T01`/`draft.md`, and removed orphan `atlas.html` to match `include_atlas: false`.
3. **`01-uv-vs-pip-micro` ([MAJOR] Weak `DOC_CODE_GAP` + PEP 723 / `uv.lock` conflation)**:
   - Replaced tautological offline-cache note in `R03` with real Docker/OverlayFS primary gaps from `docs.astral.sh/uv/guides/integration/docker/`: default hardlink failure across OverlayFS boundaries (`UV_LINK_MODE=copy`) and automatic GitHub CPython downloads (`UV_PYTHON_DOWNLOADS=never`).
   - Separated single-file PEP 723 (`uv lock --script`) from multi-file `pyproject.toml` + `uv.lock`, qualified the `10x–100x` benchmark condition, and lowered unlinked internal workload notes to `confidence: "med"`.
4. **`02-git-worktree-threads` ([MAJOR] Unverified "1 second" timing + routine omission + slop variant)**:
   - Removed unverified "in under a second" / "1초 만에" / "1초 설치" claims, aligned `[3/4]` body with `T04` + `T05`, added explicit `cp .env` and dropped redundant `git worktree prune` in `[4/4]`, and removed slop-adjacent phrases ("잘못 쓰신 게 아닙니다", "물리 브레이크").
