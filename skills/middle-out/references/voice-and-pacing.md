# Voice, Pacing & Anti-Slop Rules (`K04` & `F03`)

Good collisions die when wrapped in generic AI prose, Western ad-copy translationese, or ungrounded first-person anecdotes.
Load this file at **Step 3** before writing `draft.md` or polishing `emitted_beat`.

---

## 1. Banned AI Slop & Translationese Patterns (Enforced by `K04_ANTI_SLOP_VOICE`)

`verify_middle_out.py` fails (`[E_AI_SLOP]`) if any of the following phrases appear in `emitted_beat`, `collision_logic`, or `draft.md`:

### Korean Banned Phrases
- `흥미로운 대목은`
- `변화의 씨앗`
- `판도를 바꿀`
- `판도를 완전히`
- `혁신적인 패러다임`
- `게임 체인저`
- `결이 다르다`
- `무거운 청구서`
- `새로운 지평을 열`
- `당신 탓이 아닙니다`
- `단순한 도구가 아니라`

### English Banned Phrases
- `delve into`
- `game-changer`
- `paradigm shift`
- `testament to`
- `in today's fast-paced world`
- `revolutionize the way`
- `unlock the full potential`
- `seamless synergy`
- `not just a tool, but`

---

## 2. Core Rewrite Discipline

1. **Concrete scenes over abstract nouns**: Replace "워크플로우 비효율" with "포트 3000이 안 닫혀서 `lsof` 치고 PID 잡는 5분".
2. **Peer voice over podium voice**: Write like an engineer or producer talking across a desk, not a stage announcer lecturing an audience.
3. **Zero fabricated 1st-person experience in `L2` dialogues**: Keep opinion framing (`제 생각엔`, `이 지점이 핵심으로 보입니다`), but never invent lived anecdotes (`제가 직접 써 봤는데요`, `저도 겪어 봤는데요`) for AI hosts (`[E_L2_FABRICATED_EXPERIENCE]`).
4. **Zero unearned adjectives**: Cut words like "압도적", "강력한", "완벽한", "revolutionary", "robust". Let the colliding Left/Right facts carry the weight.

---

## 3. Block Formatting & Event Traceability Contract for `draft.md`

When using structured formats (`threads_4p`, `exec_brief`, `dialogue_script`, `stage_script`, `essay_outline`), delimit each unit with `## [k/N]` and declare its source event IDs on a `> events:` metadata line:

```markdown
## [1/3] Scene 1 — Opening Hook
> events: E01, E02

[jimin]: Opening line with a genuine question?
[hyunwoo]: Grounded explanation plus a reciprocal check question?
```

`verify_middle_out.py` verifies both:
- Every structured `## [k/N]` block traces back to `>= 1` valid `event_id` (`[E_UNMAPPED_DRAFT_BLOCK]`, `[E_DANGLING_DRAFT_EVENT]`).
- Each block body (excluding `> events:` metadata lines and HTML comments) stays within `copy_budget.block_max_chars`.
