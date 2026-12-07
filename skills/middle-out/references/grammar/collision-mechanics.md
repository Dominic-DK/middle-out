# Collision Mechanics Vocabulary (`C01`–`C08`)

Every trigger card in `collisions.json` must declare one mechanism from this catalog.
Plain listing (`Left` spec dump) or generic sympathy (`Right` cliché) is never a collision.
A collision occurs only when **verified atoms from opposite sides (or >=2 entities) reframe each other across the hinge**.

---

## `C01_SCALE_IRONY` — Scale & Capability Inversion
- **One-line definition**: Put an impressive capability, title, or scale on the exact same balance beam as a laughably small bottleneck or failure.
- **Join formula**: `High-status / high-metric atom` × `Tiny humiliating friction or inverse metric` -> expose absurdity.
- **When to use**: Opening hooks in `L1`–`L5`; instantly grabs attention without raising your voice.
- **When to avoid**: When the numeric gap is trivial (e.g., 10% difference is not irony; aim for an order of magnitude or categorical mismatch).
- **Before (1D fail)**: "Our CLI prevents port conflicts when running multiple dev servers."
- **After (Collision)**: "You orchestrate four AI coding agents in parallel, yet you still burn ten minutes a day running `lsof -i` and `kill -9` by hand because a ghost server refused to die."

## `C02_ELIMINATION_LOCK` — Sequential Alternative Elimination
- **One-line definition**: Knock down the two obvious alternatives already sitting in the audience's head using concrete failure facts until only the hinge remains standing.
- **Join formula**: `Right ALT_FAILURE / OBJECTION #1` + `ALT_FAILURE #2` × `Left MECHANISM / SAFETY_GUARD` -> inevitability.
- **When to use**: Core proof section of `L1` product pitches, `L3` architecture proposals, and `L4` build-vs-buy reviews.
- **When to avoid**: Strawmanning competitors without verifiable failure modes. Every eliminated option must cite a real atom.
- **Before (1D fail)**: "Our approach is safer and faster than other tools."
- **After (Collision)**: "Full-screen automation demands unrestricted control you have to babysit, while raw disk permissions expose unrelated secrets—leaving per-app scoped read bridges as the only architecture that stays safe."

## `C03_JUJITSU_FLIP` — Marketing Jujitsu / Pratfall Inversion
- **One-line definition**: Stop hiding a visible constraint, limitation, or scar; collide it directly with the audience's unspoken anxiety so the limitation becomes the exact qualification for trust.
- **Join formula**: `Left CONSTRAINT / SCAR / TRADEOFF` × `Right HIDDEN_ANXIETY / OBJECTION` -> defect becomes safety guarantee.
- **When to use**: Whenever a skeptical expert audience will immediately spot what your tool *does not* do (read-only mode, slower check, strict scope, small team).
- **When to avoid**: Genuine bugs that hurt users with no upside; only flip deliberate constraints or honest scars.
- **Before (1D fail)**: "Sorry, currently our tool only reads data and requires manual confirmation before sending."
- **After (Collision)**: "Anyone who actually runs autonomous agents knows how confidently they misfire; zero outbound-send code and a mandatory manual trigger aren't missing features—they are the physical brake."

## `C04_RICOCHET` — Bank-Shot Target Reframing
- **One-line definition**: Build up as if praising or discussing Subject A, then angle the shared axis so the punch lands squarely on Subject B (or the audience's real pain).
- **Join formula**: `Atom(A)` -> shared axis -> surprise hit on `Atom(B)`.
- **When to use**: `L2` multi-entity roasts/panels (gold standard), or sparingly in `L1` to contrast mainstream defaults against power-user reality.
- **When to avoid**: Executive memos (`L3`) where indirect snark undermines credibility.
- **Before (1D fail)**: "Person B has failed several startups and talks too much about vision."
- **After (Collision)**: "We love how VC Park preaches 'capital-efficient discipline'—right before leading a seed round into Founder Han's third pivot that burned 18 months of runway on an unreleased waitlist."

## `C05_SHARED_SCAR` — Hidden Trap Exoneration
- **One-line definition**: Show that a frustrating failure the audience blamed on themselves was actually caused by an undocumented systemic trap you uncovered on the Left.
- **Join formula**: `Right SILENT_FATIGUE / ALT_FAILURE` × `Left SCAR / ARTIFACT_DETAIL` -> instant insider solidarity.
- **When to use**: Technical developer marketing (`L1`), engineering essays (`L5`), and peer-level trust building.
- **When to avoid**: When you did not actually measure or reproduce the underlying trap.
- **Before (1D fail)**: "We built a catalog of 500 system actions to make scripting easier."
- **After (Collision)**: "If you spent a weekend trying to automate local scripts and gave up, it wasn't your syntax: undocumented keys silently return `0` with no error, and Unicode normalization quirks hang processes for 60 seconds."

## `C06_MIRROR_PARADOX` — Inverse Symmetry
- **One-line definition**: Place two trajectories or choices moving in opposite directions along the same axis side by side to expose a structural paradox.
- **Join formula**: `Trajectory A (X -> Y)` × `Trajectory B (Y -> X)` -> shared mirror tension.
- **When to use**: `L2` cast comparisons, `L4` market strategy contrasts, and `L5` narrative turns.
- **When to avoid**: When the two subjects do not actually share an underlying axis.
- **Before (1D fail)**: "Speaker A left big tech for open source, while Speaker B commercialized his hobby project."
- **After (Collision)**: "Kim quit a principal engineer salary to beg for GitHub Sponsors, while Han turned a weekend fork of Kim's library into an enterprise SaaS—both sitting at the same table pretending the other sold out."

## `C07_COUNTER_MYTH` — Empirical Myth Inversion
- **One-line definition**: Collide a widely repeated industry dogma on the Right with a sharp, verified measurement or counterexample on the Left.
- **Join formula**: `Right CONVENTIONAL_MYTH / OBJECTION` × `Left MEASURED_DELTA / PILOT_METRIC` -> frame flip.
- **When to use**: Opening theses for `L3`, `L4`, and `L5`; cutting through hype cycles.
- **When to avoid**: Contrarianism without numbers or primary verification.
- **Before (1D fail)**: "You don't always need to re-index everything to improve retrieval accuracy."
- **After (Collision)**: "Everyone assumes poor recall demands a full vector re-embedding, yet preserving 2-row table headers at zero re-index cost lifted exact accuracy by +3.30 points across 1,700 queries."

## `C08_CHAIN_CALLBACK` — Compounding Callback
- **One-line definition**: Re-bind an atom planted in an earlier beat with a brand-new atom from a later beat so the payoff compounds instead of resetting.
- **Join formula**: `Earlier Trigger Atom(s)` + `New Opposite-Side Atom` -> closing snap.
- **When to use**: Final block of threads (`L1`), closing speaker/finale (`L2`), conclusion of essays/briefs (`L3`–`L5`).
- **When to avoid**: Standalone single-card outputs with no preceding setup.
- **Before (1D fail)**: "In summary, try our tool today and let us know what you think."
- **After (Collision)**: "So next time your four autonomous agents stall over one zombie port—or your teammate blames 'bad luck' on a silent exit code—hand the latch to the machine and keep the kill switch in your own hand."
