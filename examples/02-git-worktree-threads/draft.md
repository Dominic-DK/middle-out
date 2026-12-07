# Stop Stashing: git worktree for Parallel Coding Agents

## [1/4] 병렬 에이전트 시대의 단일 폴더 병목
> events: E01

터미널에 코딩 에이전트를 3-4개씩 띄워 놓고 정작 작업 폴더는 하나만 쓰다 수정본이 엉키고 `git stash` 충돌 푸는 경우가 흔합니다.

브랜치마다 독립 폴더와 인덱스를 떼어 주는 `git worktree`는 이미 Git에 기본 내장된 명령어입니다. 별도 설치도 필요 없고, 같은 `.git` 객체 저장소를 공유해 원격에서 다시 받아올 일도 없습니다.

## [2/4] stash와 중복 clone이 새는 지점 + 첫날 실패의 진짜 원인
> events: E02, E03

`git stash`는 두세 번만 쌓여도 pop 충돌이 나고 맥락이 끊깁니다. 아예 `git clone`을 하나 더 받으면 `.git` 이력이 중복 복사되고 로컬 커밋도 서로 안 보입니다.

예전에 worktree를 써봤다가 첫 테스트부터 깨져서 접었다면 원인은 `.gitignore`입니다. 새 워크트리엔 추적 파일만 내려오고 `.env`와 `node_modules`는 비어 있습니다. 생성 직후 `.env`를 복사하고 pnpm·uv 같은 글로벌 캐시로 재설치하면 바로 붙습니다.

## [3/4] 귀찮아 보이는 fatal 에러와 프롬프트보다 강한 격리
> events: E04, E05

worktree를 쓰다 처음 걸리는 게 이미 체크아웃된 브랜치를 다른 폴더에서 못 열게 막는 기본 fatal 에러입니다.

에이전트마다 역할 프롬프트를 아무리 정교하게 나눠 놔도 같은 폴더에서 같은 브랜치를 건드리면 테스트 파일 하나만 겹쳐도 작업이 통째로 엉킵니다. 두 세션이 같은 브랜치에 동시에 커밋을 밀어 넣지 못하게 막는 이 기본 제약이 긴 주의 문구보다 확실한 격리 장치입니다.

## [4/4] 세 줄 루틴으로 끝내기
> events: E06

다음에 에이전트를 병렬로 띄울 땐 stash 대신 이 루틴만 돌려보세요.

1) `git worktree add -b feat/a ../repo-a`
2) `cp .env ../repo-a/` 후 캐시 기반 의존성 설치
3) 머지 후 `git worktree remove ../repo-a`

공식 문서: https://git-scm.com/docs/git-worktree
여러분은 병렬 에이전트 돌릴 때 작업 폴더를 어떻게 나누고 계신가요?
