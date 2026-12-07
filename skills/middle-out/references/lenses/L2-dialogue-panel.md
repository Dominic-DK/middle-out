# Lens L2 — Informational Dialogue, Podcast & Analytical Panel

- **Lens ID**: `L2`
- **Event Domain**: `dialogue_inquiry` (`Dialogue & Inquiry Events`)
- **Default Topology**: `bridge` (Left Primary Facts & Mechanisms × Hinge Tension × Right Listener Questions & Perspective Splits; also supports `symmetric_n` for multi-panelist tables with distinct corpora)
- **Default Surface Format**: `dialogue_script` (multi-speaker conversational beats with `[speaker_id]: ...` turns)
- **Tone Invariant**: Zero mockery, zero roast jabs, zero fabricated first-person personal anecdotes by AI hosts.

---

## 1. Allowed Atom Categories (Enforced by `verify_middle_out.py`)

### Left Ledger (`left_ledger.json`) — Primary Facts & Mechanisms
- `PRIMARY_FACT`: Specification rules, documented definitions, RFC clauses, or official behavior that contradicts casual shorthand.
- `MECHANISM_DETAIL`: Concrete step-by-step protocol, runtime, or architectural mechanics explaining *how* a system actually behaves.
- `EMPIRICAL_DELTA`: Measured before/after differences (latency, payload size, CPU, cost, accuracy) with explicit conditions.
- `BOUNDARY_CASE`: Exact edge conditions where the mechanism stops helping, breaks, or flips tradeoff direction.
- `HISTORICAL_CONTEXT`: Verified origin or design timeline explaining why an unexpected naming or architecture exists.

### Right Reality (`right_reality.json`) — Listener World & Perspective Splits
- `COMMON_ASSUMPTION`: What practitioners or listeners routinely assume from names, slogans, or surface habit.
- `LISTENER_QUESTION`: The exact puzzled or skeptical follow-up question a sharp listener asks mid-episode.
- `INTERPRETIVE_SPLIT`: Genuine point of divergence where two hosts or experts weigh the same verified evidence differently.
- `PRACTICAL_DILEMMA`: Real engineering or everyday decision tension where there is no free lunch.

---

## 2. Allowed Emitted Event Types (`collisions.json["events"]`)

Only these six `dialogue_inquiry` event types are permitted under `L2`:
- `COUNTERINTUITIVE_OPEN`: First-minute hook colliding a `COMMON_ASSUMPTION` with a sharp `PRIMARY_FACT` or `EMPIRICAL_DELTA` (`J06_ASSUMPTION_INVERSION` / `J01_PROPORTION_CONTRAST`).
- `LISTENER_QUESTION_BRIDGE`: Voices a concrete `LISTENER_QUESTION` and resolves it directly through `MECHANISM_DETAIL` (`J04_HIDDEN_CAUSE_LINK`).
- `PERSPECTIVE_SPLIT`: Exposes a genuine `INTERPRETIVE_SPLIT` where Host A and Host B evaluate the same verified facts from distinct operational priorities (`J05_SYMMETRIC_DIVERGENCE`).
- `CAUSE_MECHANISM_UNPACK`: Translates a confusing symptom or misbehavior into a clear causal chain or concrete analogy (`J04_HIDDEN_CAUSE_LINK`).
- `BOUNDARY_CHECK`: Pinpoints the exact `BOUNDARY_CASE` where a good default turns risky or stops paying off (`J03_BOUNDARY_REFRAME` / `J02_CONSTRAINT_ELIMINATION`).
- `SYNTHESIS_CALLBACK`: Closing exchange re-binding the opening assumption with the unpacked boundary (`J07_COMPOUND_CALLBACK`).

---

## 3. Domain Gates Activated Automatically for `L2`

1. **`D_L2_PERSPECTIVE_AND_INQUIRY`**: Must join `>= 1` Right `LISTENER_QUESTION` or `INTERPRETIVE_SPLIT` atom and emit `>= 1` `PERSPECTIVE_SPLIT` or `LISTENER_QUESTION_BRIDGE` event.
2. **`D_L2_DIALOGUE_BALANCE`** (active for `dialogue_script` or when `>= 2` speakers are declared in `hinge.json["entities"]`):
   - Parses `[speaker_id]: ...` lines across `draft.md`.
   - Enforces spoken character share balance (`30%–70%` per speaker for 2 speakers; `15%–60%` for 3+ speakers).
   - Enforces reciprocal inquiry: **every declared speaker** (including the explainer) must ask at least one genuine question (`?`) across the script.
   - Blocks fabricated 1st-person personal experience (`제가 직접 써 봤는데요`, `저도 겪어 봤는데요`, `I personally tried`) unless `allow_first_person_experience: true` is explicitly set in `hinge.json`, while preserving legitimate opinion framing (`제 생각엔`).

---

## 4. Recommended Dialogue Arc (`dialogue_script`)

1. **Scene 1 (Opening Hook & Question)**: `COUNTERINTUITIVE_OPEN` + `LISTENER_QUESTION_BRIDGE` — Break the opening misconception cleanly and hand the floor back with a genuine question from both speakers.
2. **Scene 2 (Mechanism & Perspective Split)**: `CAUSE_MECHANISM_UNPACK` + `PERSPECTIVE_SPLIT` — Unpack how the mechanism actually works, then let the two speakers disagree constructively on where the real leverage lies.
3. **Scene 3 (Boundary & Synthesis Callback)**: `BOUNDARY_CHECK` + `SYNTHESIS_CALLBACK` — Draw the exact failure boundary and close by looping back to Scene 1's opening misconception.
