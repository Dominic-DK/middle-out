# Lens L1 — Product Positioning, Launches & Sales Narratives

- **Lens ID**: `L1`
- **Default Topology**: `bridge` (Left Supply/Builder Truth × Hinge Product × Right Target Reality)
- **Primary Outputs**: Social threads (`threads_4p`), landing hero & comparison sections, launch posts, founder cold emails (`cold_email`)

---

## 1. Allowed Atom Categories (Enforced by `verify_middle_out.py`)

### Left Ledger (`left_ledger.json`) — Builder / Product Truth
- `ORIGIN_SPARK`: The concrete moment of frustration or breakage that forced the builder to create the hinge.
- `METRIC`: Verified numbers (latency, cost, footprint, error reduction, benchmark count, lines of code, zero-dependency facts).
- `SCAR`: Failed earlier versions, dead ends, undocumented platform traps discovered the hard way.
- `CONSTRAINT`: Things deliberately *not* built or locked down (read-only mode, manual confirmation, offline-only, no telemetry).
- `MECHANISM`: Exact technical or workflow lever that makes the hinge work without hand-waving.

### Right Reality (`right_reality.json`) — Target Audience & Alternatives
- `DAILY_IRONY`: The gap between the target's sophisticated setup and the embarrassing manual workaround they still tolerate daily.
- `ALT_FAILURE`: Verifiable failure modes of the two obvious alternatives the target already knows (too risky, too heavy, breaks on edge cases).
- `HIDDEN_ANXIETY`: The quiet fear experts hold that generic marketing ignores (rogue automation, secret leaks, vendor lock-in, wasted weekends).
- `VERNACULAR`: Exact complaints, idioms, and mental models captured from real developer/user threads, issues, or reviews.

---

## 2. Conditioned Scout Instructions

- **Left Scout Brief**: Read the repo, commit logs, tests, benchmarks, and bug notes—never stop at README marketing bullets. Ask: *"Which measured scar or intentional constraint will make a skeptical power user nod?"*
- **Right Scout Brief**: Inspect real user discussions (GitHub issues, Hacker News, Reddit, Threads, support forums) with the hinge summary open beside you. Ask: *"What workaround are advanced users embarrassed to still do by hand, and why did they already reject the obvious alternatives?"*

---

## 3. Recommended Collision Arc (`threads_4p` / Launch Narrative)

1. **Beat 1 (Hook)**: `C01_SCALE_IRONY` — Collide the target's advanced stack (`DAILY_IRONY`) with the tiny humiliating gap (`ORIGIN_SPARK`).
2. **Beat 2 (Elimination)**: `C02_ELIMINATION_LOCK` + `C05_SHARED_SCAR` — Eliminate the two obvious workarounds (`ALT_FAILURE`) and reveal the hidden trap uncovered while building (`SCAR` + `MECHANISM`).
3. **Beat 3 (Trust Flip)**: `C03_JUJITSU_FLIP` — Turn your strictest deliberate boundary (`CONSTRAINT`) into the exact safety guarantee the expert audience secretly wants (`HIDDEN_ANXIETY`).
4. **Beat 4 (Action + Callback)**: `C08_CHAIN_CALLBACK` — Loop back to Beat 1's friction with install command, proof metric (`METRIC`), and one focused question.
