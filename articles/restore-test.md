# 복원 테스트

> **복원 테스트**는 백업 파일을 **실제로 다른 곳에 되살려 보고** 데이터와 앱이 정상인지 확인하는 점검이다. 백업 작업이 "성공"이라고 떠도 복원이 된다는 보장은 아니다.

## 쉽게 말하면
소화기를 사 놓기만 하고 한 번도 눌러 보지 않은 것과 같다. 불이 난 날 안 나오면 늦다. 정기 소방 훈련처럼 가끔 복원해 봐야 진짜 백업이다.

## 자세히
(DEV Community "PostgreSQL Backup Verification" 글 확인, 검색 요약 보강 — 공식 pg_restore 문서에서 플래그를 한 번 더 확인할 것)
- **검증 4단계**: ① 파일 존재·크기·시각 → ② 무결성(체크섬, 잘리지 않았나) → ③ 구조(`pg_restore --list`로 읽히는지, 표·행 수) → ④ **전체 복원**: 테스트 환경에 복원하고 앱 연결·무결성 쿼리까지.
- **명령 예(PostgreSQL 사용자 정의 포맷)**
  - 읽기 가능 여부: `pg_restore --list backup.dump > /dev/null`, 종료 코드 확인
  - 체크섬: 백업 시 `sha256sum backup.dump > backup.dump.sha256`, 복원 전 `sha256sum -c`
  - 복원: `createdb restore_test` → `pg_restore -d restore_test backup.dump` → 표 개수·최신 타임스탬프·고아 행 확인
  - PITR(시점 복구)용 기본 백업은 `pg_verifybackup`, WAL 조각이 끊기지 않았는지도 확인
- **같이 확인**: 복원에 걸린 **시간**(목표 복구 시간 RTO에 맞나), 디스크 여유, **운영과 같은 주 버전** 복원(버전이 다르면 오래 걸린 뒤 실패할 수 있음).
- **주기(글의 권장)**: 백업마다 종료 코드·크기·체크섬 / 매일 `--list` / 매주 부분 복원 / **매월 전체 복원+앱 연결** / 분기 재난 복구 훈련. 가능한 한 자동화하고 실패는 즉시 알림.
- 스키마 변경(마이그레이션) 전 백업이라면 이 테스트가 "되돌릴 수 있다"는 마지막 보증이다.

## 그림으로 보기
```mermaid
flowchart TD
  B["백업 파일"] --> L1["1. 존재·크기"]
  L1 --> L2["2. 체크섬"]
  L2 --> L3["3. pg_restore --list"]
  L3 --> L4["4. 테스트 DB에 전체 복원"]
  L4 --> V["표·행 수, 최신 시각, 앱 연결 확인"]
  V --> T["복원 시간 기록 (RTO 비교)"]
```
```mermaid
sequenceDiagram
  participant J as 백업 작업
  participant S as 저장소
  participant R as 복원 테스트
  J->>S: 덤프 저장
  R->>S: 최신 덤프 가져옴
  R->>R: 임시 DB에 복원
  R-->>J: 성공/실패 알림
```

## 예시
```bash
createdb restore_test
pg_restore -j 4 -d restore_test backup.dump
psql -d restore_test -c "SELECT count(*) FROM users"
dropdb restore_test
```
- 작은 서비스라면 매달 첫 주 30분을 달력에 넣고, 복원한 DB로 앱을 한 번 띄워 로그인해 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 백업 성공 로그 | 파일이 만들어졌다는 뜻일 뿐 |
| 복원 테스트 | 실제로 되살아나는지 확인 |
| RTO / RPO | 복구까지 걸리는 시간 / 잃어도 되는 데이터 시점 |
| [변경 전 DB 백업](#db-backup-before-change) | 복원 테스트가 보증해 주는 대상 |

## 더 읽을거리
- [PostgreSQL Backup Verification (DEV Community)](https://dev.to/piteradyson/postgresql-backup-verification-how-to-test-and-validate-your-postgresql-backups-b2f) — 검증 단계·주기.
- [PostgreSQL pg_restore 문서](https://www.postgresql.org/docs/current/app-pgrestore.html) — 옵션 확인용(이번 실행에선 열지 않음).
