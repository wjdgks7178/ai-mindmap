# 스테이징 리허설

> **스테이징 리허설**은 운영 DB를 바꾸기 전에, **운영과 비슷한 크기·모양의 복사본에 같은 마이그레이션을 먼저 실행**해 보고 소요 시간·잠금·오류를 확인하는 연습이다.

## 쉽게 말하면
공연 전 무대 리허설과 같다. 빈 연습실에서 3분 만에 끝난 동선이, 관객 1,000명이 꽉 찬 실제 무대에선 20분 걸릴 수 있다. 그래서 "실제와 비슷한 규모"로 연습해야 한다.

## 자세히
(HackerNoon 사례 글, Neon 블로그 확인 — 둘 다 개인·벤더 글이라 일화 수준)
- **왜 필요한가 — 사례**: PostgreSQL에서 `ALTER COLUMN ... TYPE NUMERIC(6,4)` 한 줄이 CI(데이터 40행)에선 **14ms**였지만 운영(1,430만 행)에선 표를 다시 쓰며 `ACCESS EXCLUSIVE` 잠금을 **19분** 잡아 결제 API가 멈췄다. 이유 3가지: ① **데이터 양**, ② **지저분한 실제 데이터**(옛 송장 31만 건의 NULL 등 제약 위반), ③ **동시 접속**(분석 쿼리가 잠금을 쥐고 있으면 DDL이 기다리고 뒤의 모든 쿼리가 줄을 선다).
- **리허설에서 확인할 것**: 실행 시간, 어떤 잠금·알고리즘을 쓰는지, 제약 추가 시 기존 데이터가 통과하는지, 실패 시 중단·복구 경로, 복원 시간.
- **같이 쓰는 안전장치(해당 글의 권고)**: `lock_timeout`(예: 3s)로 잠금 못 잡으면 빨리 실패, `CREATE INDEX CONCURRENTLY`, `CHECK`·`NOT NULL`을 `NOT VALID`로 추가 후 `VALIDATE CONSTRAINT`, 컬럼 타입 변경은 expand-and-contract, 대량 변경은 키셋 페이지네이션으로 배치. CI에서 마이그레이션 정적 점검.
- **스테이징은 운영과 어긋난다(drift)**: 데이터 스냅샷은 금방 낡고, 핫픽스로 스키마가 달라지고, 익명화가 데이터 성질을 바꾼다(Neon). 복사 방식은 야간 갱신(최대 24시간 지연)이나 **복사 후 쓰기 시점 분기(DB 브랜칭, copy-on-write)**로 보완한다. 브랜칭은 벤더가 파는 기능이라 장단을 따져 볼 것.
- **현실적 타협**: 전체 복사가 비싸면 통계가 비슷한 큰 합성 데이터(수백만 행, NULL 포함)로 시간 예산을 정해 CI에서 돌린다.

## 그림으로 보기
```mermaid
flowchart LR
  P["운영 DB"] --> S["익명화된 복사본 또는 브랜치"]
  S --> R["같은 마이그레이션 실행"]
  R --> M["시간·잠금·오류 기록"]
  M -->|"문제 없음"| D["운영에 적용"]
  M -->|"문제"| F["마이그레이션 수정 후 재리허설"]
```
```mermaid
sequenceDiagram
  participant A as 긴 분석 쿼리
  participant M as ALTER TABLE
  participant Q as 새 쿼리들
  A->>A: 잠금 보유 중
  M->>M: 잠금 대기
  Q->>Q: M 뒤에서 줄 섬
  Note over Q: 서비스 지연·장애
```

## 예시
```sql
SET lock_timeout = '3s';
-- 리허설 DB에서 시간 측정
\timing on
ALTER TABLE invoices ADD COLUMN tax_rate2 NUMERIC(6,4);
```
- AI가 만든 마이그레이션을 운영 전에 `restore_test` DB(복원본)에 먼저 적용해 소요 시간을 기록해 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스테이징 리허설 | 운영과 비슷한 데이터로 **실제 실행** |
| CI 테스트 | 작은 데이터, 로직 확인 위주 |
| [복원 테스트](#restore-test) | 백업이 살아나는지 확인 |
| [앞으로 고치기 vs 되돌리기](#roll-forward-vs-rollback) | 리허설을 통과 못 했을 때 전략 |

## 더 읽을거리
- [Our PostgreSQL migration took 14 ms in CI and 19 minutes in production (HackerNoon)](https://hackernoon.com/our-postgresql-migration-took-14-milliseconds-in-ci-and-19-minutes-in-production) — 사례와 안전 규칙.
- [Why your staging database never matches production (Neon)](https://neon.com/blog/why-your-staging-database-never-matches-production) — drift와 브랜칭(벤더 글).
