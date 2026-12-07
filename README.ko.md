# middle-out (v1.0.0)

[English](./README.md) · **한국어**

> **중간 경첩(제품·의사결정·패널·제안·테제)에서 출발해 좌측(원천 팩트·수치·삽질·제약)과 우측(타깃 현실·기존 대안의 실패·반론·무대 역학)을 조건부 역추적한 뒤, 8대 충돌 문법(`C01`–`C08`)으로 강제 조인하고 주제×범위별 동적 봉인 결정론 게이트로 검증하는 범용 에이전트 스킬입니다.**

- **외부 의존성 0개:** Python 3.9+ 표준 라이브러리만으로 스캐폴딩(`scaffold.py`), 동적 검증(`verify_middle_out.py`), 오프라인 3단 아틀라스 렌더링(`render_atlas.py`)까지 완결됩니다.
- **100% 오프라인(`file://`) 인터랙티브 아틀라스:** 외부 CDN 호출 0건의 단일 HTML(`atlas.html`)로 좌측 원장 ↔ 중간 경첩 ↔ 우측 충돌 탄약고·초안의 연결 고리를 클릭 한 번으로 역추적합니다.
- **호환 환경:** Claude Code (`~/.claude/skills`), OpenAI Codex / Antigravity (`~/.agents/skills`) 등 `SKILL.md` 지원 에이전트 전반.
- **라이선스:** MIT

---

## 왜 정방향 리서치만으로는 연결이 밋밋한가

일반적인 정방향 지식 파이프라인(`문서 축적 -> 위키 정리 -> 질문 1개 답변`)은 사실 조회에는 강하지만, **서로 다른 두 세계가 하나의 매개체(경첩) 위에서 부딪혀 설득력·재미·결정력을 만들어야 하는 문제**에서는 양쪽 중 한쪽으로 무너집니다.

- 좌측만 늘어놓으면 개발자 사양서(`E_SPEC_DUMP`)가 되고,
- 우측만 읊으면 근거 없는 광고 클리셰(`E_EMPTY_EMPATHY`)가 되며,
- 다자 패널·로스트에서 한 사람만 따로 떼어 말하면 1차원 위키 요약(`E_ONE_DIMENSIONAL`)으로 힘없이 끝납니다.

`middle-out`은 방향을 뒤집어 **ReelForge식 얇은 중심축 디렉터 + 주제별 모듈 라우팅 구조**를 취합니다. `SKILL.md`는 절차와 라우팅 포인터만 소유하고, 넣는 주제에 따라 **5대 도메인 렌즈(`L1`~`L5`) 중 딱 1개만 선택 로드**해 규칙 희석을 막습니다.

```mermaid
flowchart LR
  C["Step 0 · 중심 경첩 고정<br/>렌즈 L1..L5 × 범위 micro/standard/deep<br/>동적 게이트 플랜 SHA-256 봉인"]
  L["Step 1A · 좌측 원장<br/>1차 출처 팩트·수치·삽질·제약"]
  R["Step 1B · 우측 현실<br/>타깃 모순·대안 실패·반론·무대 역학"]
  X["Step 2 · 다중 조인 충돌<br/>C01..C08 강제 결합 + 거시 축"]
  D["Step 3 · 매체 초안 + 오프라인 아틀라스<br/>draft.md + file:// atlas.html"]
  G["Step 4 · 동적 게이트 + 적대적 크리틱<br/>verify_middle_out.py + 독립 감사 수정"]

  C --> L
  C --> R
  L --> X
  R --> X
  X --> D
  D --> G
  G -. "실패 또는 약한 훅 시 수정 재검증" .-> X
```

---

## 주제 × 범위 기반 동적 봉인 결정론 게이트

작은 키워드 판단(`micro`)에 대형 프로젝트용 12개 게이트를 억지로 씌우면 불필요한 분량 부풀리기가 생기고, 반대로 실행 도중 에이전트가 임의로 게이트를 빼버리면 검증이 무력화됩니다. `scaffold.py`는 시작 시점에 **`lens` × `scope` × `features`** 조합으로부터 이 작업에 꼭 필요한 `K`개 결정론 게이트와 임계치를 동적 컴파일하고, 핵심 제약값(`cutoff_date`, 금지어·마스킹 목록, 카피 예산, 엔티티 목록)까지 묶어 SHA-256 해시로 `hinge.json["gate_plan"]`에 봉인합니다.

| 계층 | 동적 활성 게이트 | 역할 |
| :--- | :--- | :--- |
| **보편 코어 (항상 4개)** | `K01_HINGE_AND_SEAL`, `K02_PROVENANCE_LOCK`, `K03_MULTI_HOP_JOIN`, `K04_ANTI_SLOP_VOICE` | 봉인 변조 차단, 출처/URL 무결성, 좌×우(또는 2인 이상) 강제 조인, 한·영 AI 번역투 금지 |
| **범위 연동 (1~2개)** | `S01_COLLISION_AXES`(`standard`/`deep` 전용), `S02_MECHANISM_SPREAD`(`micro` 3/2, `standard` 6/3, `deep` 10/4) | `micro`에서는 거시 축 강제를 꺼 과잉 패딩을 막고, 범위가 커질수록 구조적 폭을 강화 |
| **렌즈 도메인 전용 (1~2개)** | `L1`: `D_L1_SCAR_OR_CONSTRAINT`, `D_L1_THREAD_LINK_HYGIENE`<br/>`L2`: `D_L2_ENTITY_BALANCE`<br/>`L3`: `D_L3_OBJECTION_COVERAGE`, `D_L3_HONEST_TRADEOFF`<br/>`L4`: `D_L4_PRIMARY_GAP_AUDIT`<br/>`L5`: `D_L5_SELF_MISTAKE`, `D_L5_CALLBACK_CLOSURE` | 주제 고유의 치명적 결함 차단(예: `L3` 반론 누락, `L4` 피상적 비교, `L1` 스레드 중간 링크) |
| **조건부 기능 (0~4개)** | `F01_TEMPORAL_ISOLATION`, `F02_REDACTION_GUARD`, `F03_COPY_BUDGET`, `F04_OFFLINE_ATLAS` | 시점 컷오프, 민감어 마스킹, 구조화 포맷 예산, 오프라인 아틀라스 활성화 시 자동 편입 |

---

## 실제 키워드 4종 실주행 예시 (`examples/`)

가상 목데이터 대신 실제 공개 기술·인물 1차 출처를 조사해 4개 서로 다른 렌즈와 범위로 실주행했습니다. 1차 생성 후 독립 적대적 크리틱 서브에이전트가 찾아낸 12건의 결함(할루시네이션 URL, 허위 1인칭 서사, 봉인 해시 우회 구멍, 기술적 `AND`/`OR` 오류 등)을 모두 수정·재검증한 기록이 [`examples/CRITIQUE_LOG.md`](./examples/CRITIQUE_LOG.md)에 수록되어 있습니다.

| 예시 폴더 | 렌즈 | 범위 | 토폴로지 | 동적 봉인 게이트 | 산출물 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| [`01-uv-vs-pip-micro`](./examples/01-uv-vs-pip-micro/) | `L4` 도구 비교 전략 | `micro` | `bridge` | **8개** | 실행 브리프 + [`atlas.html`](./examples/01-uv-vs-pip-micro/atlas.html) |
| [`02-git-worktree-threads`](./examples/02-git-worktree-threads/) | `L1` 워크플로 포지셔닝 | `standard` | `bridge` | **10개** | 스레드 4칸 타래 + [`atlas.html`](./examples/02-git-worktree-threads/atlas.html) |
| [`03-oss-creators-roast`](./examples/03-oss-creators-roast/) | `L2` 다자 인물 로스트 | `standard` | `symmetric_n` | **9개** | 3인 무대 대본 + [`atlas.html`](./examples/03-oss-creators-roast/atlas.html) |
| [`04-sqlite-wal-essay-micro`](./examples/04-sqlite-wal-essay-micro/) | `L5` 통념 전복 에세이 | `micro` | `bridge` | **7개** | 3단 미니 에세이 (`include_atlas: false`) |

---

## 설치 및 사용법

### 방법 A — `skills` CLI 설치

```bash
npx skills add Dominic-DK/middle-out
```

### 방법 B — 로컬 클론 및 심볼릭 링크

```bash
git clone https://github.com/Dominic-DK/middle-out.git
ln -sfn "$(pwd)/middle-out/skills/middle-out" ~/.agents/skills/middle-out
ln -sfn ~/.agents/skills/middle-out ~/.claude/skills/middle-out
```

### CLI 직접 실행 및 검증

```bash
# 1. 주제·범위에 맞는 런 초기화 및 동적 게이트 봉인
python3 skills/middle-out/scripts/scaffold.py runs/my-topic --lens L4 --scope micro --format exec_brief --title "Tool Decision"

# 2. 좌·우 원장 입력 단계 검증
python3 skills/middle-out/scripts/verify_middle_out.py runs/my-topic --stage inputs

# 3. 오프라인 3단 아틀라스 렌더 및 전체 봉인 게이트 검증
python3 skills/middle-out/scripts/render_atlas.py runs/my-topic
python3 skills/middle-out/scripts/verify_middle_out.py runs/my-topic --stage all

# 4. 전체 단위 테스트(동적 게이트 수·변조 차단·예시 4종 포함) 실행
python3 -m unittest discover -s tests -v
```
