# 데이터 나이 지표

> 데이터의 "나이" = 지금(검사 시각)과 그 데이터의 가장 최근 시각 사이의 차이. 최신성(currentness)을 숫자 하나로 재는 가장 기본적인 지표다.

## 쉽게 말하면
우유 팩에 찍힌 제조일과 오늘 날짜의 차이가 "우유의 나이"다. 데이터도 가장 최근 기록이 몇 시간 전인지 보면 낡았는지 안다. 어느 날짜(제조일 vs 입고일)를 기준으로 삼느냐에 따라 값이 달라진다.

## 자세히
- **기본 공식**: `나이 = 검사 시각 − max(시각 열)`. Soda의 `freshness(column) < 3d` 형태 검사는 `scan time − max(date_column)`을 계산해 임계값과 비교한다. `24h30m`처럼 단위를 섞어 쓸 수 있다(SodaCL 문서, 검색 결과 요약 2026-12; `< 3h` 예시 자체는 확인하지 못했다).
- **열 유형·시간대**: 기본으로 TIMESTAMP나 DATE 열에서 동작하고, 텍스트 열은 형 변환이 필요할 수 있다. 시간대 정보가 없으면 UTC로 간주한다. 시간대 불일치는 나이를 몇 시간 어긋나게 만든다.
- **dbt의 방식**: `loaded_at_field`의 `max`와 계산 시각을 비교해 통과·경고·오류를 판정한다([최신성 SLA](#freshness-sla)).
- **어느 시각을 쓰나**:
  | 기준 | 의미 | 용도 |
  |---|---|---|
  | 사건 시각 | 일이 일어난 때 | 업무 관점의 "최신 사건이 언제인가" |
  | 적재 시각 | 시스템이 받은 때 | 파이프라인 건강 점검 |
  둘의 차이는 [원천 지연](#source-delay)이다([사건 시각 vs 적재 시각](#event-time-vs-ingestion-time)).
- **집계 수준**: 테이블 전체의 최신 행 나이만 보면 일부 파티션·엔티티가 낡은 것을 놓친다. 엔티티별(고객별 마지막 갱신)·파티션별 나이의 분포(p50, p99, 최댓값)를 함께 본다.
- **함정**: ① 데이터가 없는 날은 "나이"가 커지지만 원천이 쉬는 날(휴일)일 수 있다 ② 백필로 `loaded_at`이 갱신되면 낡은 데이터가 신선해 보인다 ③ 미래 시각(시계 오류)은 음수 나이를 만든다.
- **ML 활용**: 학습 예제의 특징 나이를 로그에 남기면 "얼마나 낡은 값으로 예측했는가"를 분석할 수 있다([특징 신선도 SLA](#feature-freshness-sla)).

## 그림으로 보기
```mermaid
flowchart LR
A["테이블의 시각 열"] --> B["max 시각"]
C["검사 시각 UTC"] --> D["나이 = 검사 시각 − max"]
B --> D
D --> E["임계값과 비교"]
D --> F["엔티티·파티션별 분포"]
```

## 예시
```sql
-- 테이블 나이(분)와 엔티티별 p99
SELECT
  EXTRACT(EPOCH FROM (NOW() - MAX(updated_at)))/60 AS table_age_min,
  PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY age_min) AS entity_age_p99_min
FROM (
  SELECT customer_id,
         EXTRACT(EPOCH FROM (NOW() - MAX(updated_at)))/60 AS age_min
  FROM features GROUP BY customer_id
) t, (SELECT MAX(updated_at) AS updated_at FROM features) m;
```
(PostgreSQL 문법을 가정한 예시이며 실행 검증은 하지 않았다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 데이터 나이 | 현재와 최신 시각의 차이 |
| [최신성 SLA](#freshness-sla) | 허용 나이의 약속 |
| 지연(latency) | 처리에 걸린 시간 |
| 모델 연령 | 운영 중인 모델이 얼마나 오래됐는가 |

## 더 읽을거리
- [SodaCL: Freshness checks](https://docs.soda.io/soda-documentation/soda-v3/sodacl-reference/freshness) — `freshness(column) < 3d`, 시간대와 열 유형
- [dbt: Source freshness](https://docs.getdbt.com/docs/build/sources#source-data-freshness) — `loaded_at_field`와 경고·오류 기준
