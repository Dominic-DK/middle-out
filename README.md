# middle-out (v1.0.0)

**English** · [한국어](./README.ko.md)

> **A universal, modular Middle-Out collision research & synthesis skill for coding agents. Start from a center hinge (product, decision, cast, proposal, or thesis), run conditioned backfill on the Left ledger and Right reality, compile multi-hop collisions (`C01`–`C08`), and verify every run against a dynamically compiled, SHA-256-sealed deterministic gate profile.**

- **Zero third-party dependencies:** Runs on Python 3.9+ standard library only (`scaffold.py`, `verify_middle_out.py`, `render_atlas.py`).
- **100% offline interactive Atlas:** Renders a standalone 3-column `atlas.html` (`file://`, zero external CDN calls) with live Left ↔ Hinge ↔ Right traceability.
- **Agent compatibility:** Claude Code (`~/.claude/skills`), OpenAI Codex / Antigravity (`~/.agents/skills`), and any `SKILL.md`-compatible agent harness.
- **License:** MIT

---

## Why Middle-Out?

Forward research workflows (`accumulate documents -> build wiki -> answer one query`) work well for factual lookup, but break down whenever **two separate worlds have to collide across a shared hinge**:

- Product launches collapse into dry feature sheets (**Left-only `E_SPEC_DUMP`**) or hollow marketing clichés (**Right-only `E_EMPTY_EMPATHY`**).
- Panel/roast writing collapses into isolated one-dimensional trivia (**`E_ONE_DIMENSIONAL`**).
- Build-vs-buy memos devolve into vendor feature checklists divorced from real system bottlenecks.

`middle-out` flips the pipeline and borrows ReelForge's modular director architecture: `SKILL.md` stays a thin procedure router while domain mining lenses (`L1`–`L5`), collision mechanics (`C01`–`C08`), and voice rules load progressively so rules never dilute one another.

```mermaid
flowchart LR
  C["Step 0 · Center Hinge<br/>Lens L1..L5 × Scope micro/standard/deep<br/>Seal Dynamic Gate Plan (SHA-256)"]
  L["Step 1A · Left Ledger<br/>Primary facts, metrics, scars, constraints"]
  R["Step 1B · Right Reality<br/>Target irony, failing alts, objections, stage tension"]
  X["Step 2 · Multi-Hop Collisions<br/>C01..C08 mandatory join + axes"]
  D["Step 3 · Draft + Offline Atlas<br/>Surface copy + file:// atlas.html"]
  G["Step 4 · Dynamic Gate + Critic Loop<br/>verify_middle_out.py + Adversarial Audit"]

  C --> L
  C --> R
  L --> X
  R --> X
  X --> D
  D --> G
  G -. "Repair on FAIL or weak punch" .-> X
```

---

## Modular Lenses × Dynamic Sealed Deterministic Gates

Instead of forcing a tiny single-topic memo through the same 12-gate checklist as a flagship launch—and without allowing an agent to silently drop failing gates mid-run—`scaffold.py` compiles and SHA-256-seals the exact gate subset into `hinge.json["gate_plan"]` from **`lens` × `scope` × `features`**:

| Layer | Gates Included Dynamically | Purpose |
| :--- | :--- | :--- |
| **Core (always 4)** | `K01_HINGE_AND_SEAL`, `K02_PROVENANCE_LOCK`, `K03_MULTI_HOP_JOIN`, `K04_ANTI_SLOP_VOICE` | Anti-tamper seal, primary provenance, mandatory Left×Right (or >=2 entity) join, zero AI translationese |
| **Scope-Scaled (1–2)** | `S01_COLLISION_AXES` (`standard`/`deep` only), `S02_MECHANISM_SPREAD` (`micro`: 3/2, `standard`: 6/3, `deep`: 10/4) | Prevents vanity padding on `micro` runs while enforcing structural breadth on larger runs |
| **Lens Domain (1–2)** | `L1`: `D_L1_SCAR_OR_CONSTRAINT`, `D_L1_THREAD_LINK_HYGIENE`<br/>`L2`: `D_L2_ENTITY_BALANCE`<br/>`L3`: `D_L3_OBJECTION_COVERAGE`, `D_L3_HONEST_TRADEOFF`<br/>`L4`: `D_L4_PRIMARY_GAP_AUDIT`<br/>`L5`: `D_L5_SELF_MISTAKE`, `D_L5_CALLBACK_CLOSURE` | Enforces domain-native integrity (e.g., no unanswered objections in `L3`, real doc/code gaps in `L4`, thread link hygiene in `L1`) |
| **Conditional Features (0–4)** | `F01_TEMPORAL_ISOLATION`, `F02_REDACTION_GUARD`, `F03_COPY_BUDGET`, `F04_OFFLINE_ATLAS` | Activated automatically when `cutoff_date`, `forbid_terms`/`redact_terms`, structured formats, or Atlas output are configured |

---

## 4 Live Researched Examples (`examples/`)

Every example below was researched against primary public sources, audited by an independent adversarial critic (all 12 pass-1 findings and fixes are recorded in [`examples/CRITIQUE_LOG.md`](./examples/CRITIQUE_LOG.md)), and verified against its own sealed dynamic gate count:

| Example | Lens | Scope | Topology | Sealed Gates | Output |
| :--- | :---: | :---: | :---: | :---: | :--- |
| [`01-uv-vs-pip-micro`](./examples/01-uv-vs-pip-micro/) | `L4` Comparative Strategy | `micro` | `bridge` | **8 gates** | `exec_brief` + [`atlas.html`](./examples/01-uv-vs-pip-micro/atlas.html) |
| [`02-git-worktree-threads`](./examples/02-git-worktree-threads/) | `L1` Positioning | `standard` | `bridge` | **10 gates** | 4-part thread + [`atlas.html`](./examples/02-git-worktree-threads/atlas.html) |
| [`03-oss-creators-roast`](./examples/03-oss-creators-roast/) | `L2` Cast / Roast | `standard` | `symmetric_n` | **9 gates** | 3-creator roast script + [`atlas.html`](./examples/03-oss-creators-roast/atlas.html) |
| [`04-sqlite-wal-essay-micro`](./examples/04-sqlite-wal-essay-micro/) | `L5` Myth-Busting Essay | `micro` | `bridge` | **7 gates** | 3-beat mini essay (`include_atlas: false`) |

---

## Installation & Quick Start

### Option A — `skills` CLI

```bash
npx skills add Dominic-DK/middle-out
```

### Option B — Clone & Symlink Locally

```bash
git clone https://github.com/Dominic-DK/middle-out.git
ln -sfn "$(pwd)/middle-out/skills/middle-out" ~/.agents/skills/middle-out
ln -sfn ~/.agents/skills/middle-out ~/.claude/skills/middle-out
```

### Run the CLI Pipeline Directly

```bash
# 1. Scaffold a run and seal its dynamic gate plan
python3 skills/middle-out/scripts/scaffold.py runs/my-topic --lens L1 --scope standard --format threads_4p --title "My Launch"

# 2. Verify input ledgers before collision synthesis
python3 skills/middle-out/scripts/verify_middle_out.py runs/my-topic --stage inputs

# 3. Render offline 3-column Atlas and run full sealed verification
python3 skills/middle-out/scripts/render_atlas.py runs/my-topic
python3 skills/middle-out/scripts/verify_middle_out.py runs/my-topic --stage all

# 4. Run full unit test suite (including live example & tamper checks)
python3 -m unittest discover -s tests -v
```
