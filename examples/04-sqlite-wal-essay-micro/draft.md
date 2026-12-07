# Before Spinning Up Managed Postgres: Where SQLite WAL Actually Breaks

## [1/3] 첫날부터 관리형 Postgres를 띄우는 반사 신경
> triggers: T01

'프로덕션이면 첫날부터 관리형 Postgres를 띄워야 한다'는 통념 때문에, 초기 사용자가 수십~백 명 남짓한 서비스도 VPC 보안 그룹, 커넥션 풀, 유휴 DB 요금 계산을 맞추느라 출시 첫 주를 다 씁니다. SQLite WAL(Write-Ahead Logging) 모드는 변경분을 `-wal` 파일 끝에 덧붙이는 구조라 여러 읽기와 단일 쓰기가 서로를 막지 않으며, 프로세스 내부에서 쿼리당 네트워크 왕복 0회로 동작해 단일 서버 구간의 인프라 복잡도를 통째로 덜어냅니다.

## [2/3] busy_timeout만 믿다 0ms 만에 터지는 SQLITE_BUSY_SNAPSHOT
> triggers: T02

반대편의 '그냥 WAL만 켜면 끝'이라는 유행도 정확한 실패 지점을 숨깁니다. 실무에서 가장 자주 밟는 함정은 `PRAGMA busy_timeout`을 5초씩 걸어두고도 기본 트랜잭션인 `BEGIN DEFERRED`를 그대로 두는 실수입니다. 읽기로 시작한 연결이 뒤늦게 쓰기로 승격하려 할 때 다른 쓰기가 이미 커밋돼 스냅샷이 낡아 있으면, SQLite는 기다려 봐야 낡은 스냅샷이 복구되지 않으므로 `busy_timeout`을 0ms 우회하고 즉시 `SQLITE_BUSY_SNAPSHOT`(오류 코드 517)을 던집니다. 쓰기 경로에는 `PRAGMA busy_timeout`과 `BEGIN IMMEDIATE`를 **둘 다** 적용해야 비로소 안전한 대기열이 성립합니다.

## [3/3] 진짜 졸업 기준선: 체크포인트 스타베이션과 다중 노드 쓰기
> triggers: T03

막연한 '장난감 DB' 공포와 무작정 쓰는 WAL 만능론을 둘 다 걷어내면 판단 기준이 선명해집니다. SQLite는 기본 1,000프레임마다 자동 체크포인트로 `-wal`을 본 파일에 병합하지만, 백그라운드 작업이 오래된 읽기 트랜잭션 하나만 안 닫고 쥐고 있어도 체크포인트가 그 스냅샷을 넘지 못해 `-wal` 파일이 끝없이 커지는 체크포인트 스타베이션이 발생합니다. 읽기 수명을 짧게 유지하고 `busy_timeout` + `BEGIN IMMEDIATE` 규율을 지킬 수 있다면 단일 서버 구간은 SQLite로 충분하며, 다중 노드 동시 쓰기나 물리적 이중화가 실제로 필요해진 시점에 Postgres로 넘어가면 됩니다.
