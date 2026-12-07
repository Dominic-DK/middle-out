# Voice, Pacing & Anti-Slop Rules (`G08` & `G09`)

Good collisions die when wrapped in generic AI prose or Western ad-copy translationese.
Load this file at **Step 3** before writing `draft.md` or polishing `usable_hook`.

---

## 1. Banned AI Slop & Translationese Patterns (Enforced by `G08`)

`verify_middle_out.py` fails (`[E_AI_SLOP]`) if any of the following phrases appear in `usable_hook` or `draft.md`:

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
2. **Peer voice over podium voice**: Write like an engineer or producer talking across a desk ("열받아서 직접 뜯어봤습니다"), not a stage announcer lecturing an audience ("왜 아직도 시간 낭비를 하십니까?").
3. **Short declarative rhythm**: Alternate one sharp 15–35 char punch line with one grounded explanatory sentence carrying the real number.
4. **Zero unearned adjectives**: Cut words like "압도적", "강력한", "완벽한", "revolutionary", "robust". Let the colliding Left/Right numbers carry the weight.

---

## 3. Block Formatting Contract for `draft.md`

When using budgeted multi-block formats (`threads_4p`, `exec_brief`, `stage_script`, `essay_outline`), delimit each unit with a level-2 bracket heading:

```markdown
## [1/4] Hook — Scale Irony
Body text here...

## [2/4] Elimination Lock
Body text here...
```

`verify_middle_out.py` measures the character length of each `## [k/N]` block body (excluding metadata lines starting with `>` or HTML comments) against `copy_budget.block_max_chars`.
