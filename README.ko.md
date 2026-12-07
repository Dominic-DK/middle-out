# middle-out (v2.0.0)

[English](./README.md) · **한국어**

> **중간 경첩(제품·팟캐스트/대담 주제·제안서·기술 비교·에세이·선택형 로스트 무대)에서 출발해 좌측 원장과 우측 현실을 조건부 역추적한 뒤, 7대 톤 중립 구조 조인 연산자(`J01`-`J07`) 위에서 주어진 카테고리에 맞는 전용 이벤트(`L1`-`L6`)를 발행하고 동적 봉인 결정론 게이트로 검증하는 범용 에이전트 스킬입니다.**

- **외부 의존성 0개:** Python 3.9+ 표준 라이브러리만으로 스캐폴딩(`scaffold.py`), 동적 검증(`verify_middle_out.py`), 오프라인 3단 아틀라스 렌더링(`render_atlas.py`)까지 완결됩니다.
- **2계층 충돌 엔진 (v2.0):** 좌우가 만나는 핵심 조인 연산(`J01`-`J07`)을 조롱·광고 편향 없는 중립 구조 문법으로 재정의하고, 충돌 결과로 발행되는 이벤트 유형(`collisions.json["events"]`)이 선택한 카테고리 렌즈(`L1`-`L6`)에 따라 바뀌며 봉인·검증되도록 분리했습니다.
- **100% 오프라인(`file://`) 카테고리 적응형 아틀라스:** 외부 CDN 호출 0건의 단일 HTML(`atlas.html`)로, 렌즈에 따라 이벤트 스트림 제목·화자/패널 카드·카테고리 이벤트 유형 필터가 자동 전환됩니다.
- **호환 환경:** Claude Code (`~/.claude/skills`), OpenAI Codex / Antigravity (`~/.agents/skills`) 등 `SKILL.md` 지원 에이전트 전반.
- **라이선스:** MIT

---

## v2.0 핵심 개편: 중립 조인 연산자 × 카테고리별 이벤트 발행

초기 v1.0은 좌·우 입력 원자의 카테고리만 렌즈별로 나뉘어 있었고, 정작 핵심 충돌 지점(`collisions.json`)은 모든 도메인에 로스트·세일즈 편향의 단일 트리거 목록(`triggers`, `RICOCHET`, `JUJITSU`)을 그대로 강제하며 다자 대담까지 로스트 렌즈(`L2`)에 묶어 두는 한계가 있었습니다.

v2.0은 이를 스키마·검증기·아틀라스 전역에서 분리했습니다.

1. **7대 톤 중립 구조 조인 연산자 (`J01`-`J07`):** `J01_PROPORTION_CONTRAST`(비율·체급 대조), `J02_CONSTRAINT_ELIMINATION`(제약 소거), `J03_BOUNDARY_REFRAME`(경계·한계 재정의), `J04_HIDDEN_CAUSE_LINK`(숨은 원인 연결), `J05_SYMMETRIC_DIVERGENCE`(대칭 분기), `J06_ASSUMPTION_INVERSION`(통념 반전), `J07_COMPOUND_CALLBACK`(누적 수렴 콜백)만 보편 코어에 둡니다.
2. **카테고리 맞춤형 이벤트 발행 (`allowed_event_types` 봉인):** `scaffold.py`가 Step 0에서 렌즈별 허용 이벤트 유형을 `hinge.json["gate_plan"]`과 `collisions.json`에 함께 봉인합니다. 대담(`L2`)이나 기술 비교(`L4`)에 로스트 이벤트(`RICOCHET_JAB` 등)를 발행하면 검증기가 `[E_WRONG_CATEGORY_EVENT]`로 즉시 차단합니다.
3. **비로스트 대담·팟캐스트(`L2`)와 선택형 로스트(`L6`) 완전 분리:** `L2`는 정보형 2인 팟캐스트·분석 패널 전용으로 재설계되어 `dialogue_script` 포맷과 `D_L2_DIALOGUE_BALANCE`(화자 글자 비율 30%-70%, 화자별 질문 1회 이상, AI 진행자의 지어낸 1인칭 경험 차단)를 기본 검증합니다. 로스트 전용 원자와 이벤트는 `L6`에만 격리됩니다.

| 렌즈 | 카테고리 | `event_domain` | 해당 카테고리 전용 발행 이벤트 (`allowed_event_types`) |
| :---: | :--- | :--- | :--- |
| **`L1`** | 제품 포지셔닝·런칭 | `positioning` | `WORKFLOW_GAP_OPEN`, `WORKAROUND_ELIMINATION`, `HIDDEN_TRAP_REVEAL`, `GUARDRAIL_TRUST_BRIDGE`, `PROOF_ACTION_CALLBACK` |
| **`L2`** | 대담·팟캐스트·분석 패널 | `dialogue_inquiry` | `COUNTERINTUITIVE_OPEN`, `LISTENER_QUESTION_BRIDGE`, `PERSPECTIVE_SPLIT`, `CAUSE_MECHANISM_UNPACK`, `BOUNDARY_CHECK`, `SYNTHESIS_CALLBACK` |
| **`L3`** | 사내 제안·아키텍처 피치 | `decision_governance` | `STATUS_QUO_COST_OPEN`, `OBJECTION_DEFENSE`, `GUARDRAIL_ASSURANCE`, `EXPLICIT_TRADEOFF`, `ROLLBACK_COMMIT_CLOSE` |
| **`L4`** | 비교 전략·기술 실사 | `comparative_audit` | `WORKLOAD_MYTH_CHECK`, `PRIMARY_GAP_DISQUALIFY`, `ARCHITECTURE_CONTRAST`, `CUTLINE_AND_BORROW` |
| **`L5`** | 탐구 에세이·회고·키노트 | `narrative_thesis` | `DOGMA_BREAK_OPEN`, `FAILED_HYPOTHESIS_CONFESSION`, `COUNTERINTUITIVE_REVERSAL`, `FULL_CIRCLE_PRINCIPLE` |
| **`L6`** | 코미디 로스트·풍자 (선택형) | `roast_stage` | `TABLE_TENSION_OPEN`, `RICOCHET_JAB`, `PERSONA_GAP_ROAST`, `SELF_DEPRECATION_FLIP`, `CAST_CALLBACK_FINALE` |

---

## 실제 검증 예시 5종 (`examples/`)

| 예시 폴더 | 렌즈 | 이벤트 도메인 | 범위 | 포맷 | 동적 봉인 게이트 | 산출물 |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| [`01-uv-vs-pip-micro`](./examples/01-uv-vs-pip-micro/) | `L4` | `comparative_audit` | `micro` | `exec_brief` | **8개** | 기술 비교 브리프 + [`atlas.html`](./examples/01-uv-vs-pip-micro/atlas.html) |
| [`02-git-worktree-threads`](./examples/02-git-worktree-threads/) | `L1` | `positioning` | `standard` | `threads_4p` | **10개** | 스레드 4칸 타래 + [`atlas.html`](./examples/02-git-worktree-threads/atlas.html) |
| [`03-etag-caching-dialogue`](./examples/03-etag-caching-dialogue/) | `L2` | `dialogue_inquiry` | `standard` | `dialogue_script` | **10개** | 비로스트 2인 기술 팟캐스트 대본 + [`atlas.html`](./examples/03-etag-caching-dialogue/atlas.html) |
| [`04-sqlite-wal-essay-micro`](./examples/04-sqlite-wal-essay-micro/) | `L5` | `narrative_thesis` | `micro` | `essay_outline` | **7개** | 3단 미니 에세이 (`include_atlas: false`) |
| [`05-oss-creators-roast`](./examples/05-oss-creators-roast/) | `L6` | `roast_stage` | `standard` | `stage_script` | **9개** | 선택형 3인 로스트 무대 대본 + [`atlas.html`](./examples/05-oss-creators-roast/atlas.html) |

---

## 빠른 실행 및 검증

```bash
# 1. 주제·카테고리에 맞는 런 초기화 및 동적 게이트·허용 이벤트 봉인
python3 skills/middle-out/scripts/scaffold.py runs/my-episode --lens L2 --scope standard --title "HTTP ETag & Caching"

# 2. 좌·우 원장 입력 단계 검증
python3 skills/middle-out/scripts/verify_middle_out.py runs/my-episode --stage inputs

# 3. 오프라인 3단 아틀라스 렌더 및 전체 봉인 게이트 검증
python3 skills/middle-out/scripts/render_atlas.py runs/my-episode
python3 skills/middle-out/scripts/verify_middle_out.py runs/my-episode --stage all

# 4. 전체 단위 테스트(카테고리 이벤트 차단·L2 화자 균형·예시 5종 포함) 실행
python3 -m unittest discover -s tests -v
```
