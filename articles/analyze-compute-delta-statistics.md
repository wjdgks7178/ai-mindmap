# ANALYZE TABLE COMPUTE DELTA STATISTICS

> Delta 테이블의 데이터 스키핑 통계를 **수동으로 다시 계산**하는 명령(DBR 14.3 LTS+).

## 쉽게 말하면
도서 카드 기준을 바꿨다면 새 책부터만 새 카드가 붙는다. 옛 책에도 새 카드를 붙이려면 서가를 한 번 훑어야 한다. 그 작업이 이 명령이다.

## 자세히
(Databricks 공식 문서 직접 확인.)
- 통계 관련 속성을 바꿔도 기존 통계는 그대로고 앞으로의 쓰기에만 적용된다.
- `ANALYZE TABLE table_name COMPUTE DELTA STATISTICS`로 파일별 통계를 재계산한다.
- 통계는 파일별 min·max·null 수·레코드 수다. 이것으로 질의가 관련 없는 파일을 건너뛴다.
- [예측 최적화](#predictive-optimization)를 쓰면 `ANALYZE`가 자동으로 돌기도 한다.

## 그림으로 보기
```mermaid
flowchart TD
  A["통계 열 설정 변경"] --> B["기존 파일 통계는 그대로"]
  B --> C["ANALYZE ... COMPUTE DELTA STATISTICS"]
  C --> D["전체 파일 통계 재계산"]
```

## 예시
```sql
ALTER TABLE t SET TBLPROPERTIES('delta.dataSkippingStatsColumns'='user_id,ts');
ANALYZE TABLE t COMPUTE DELTA STATISTICS;
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ANALYZE TABLE COMPUTE STATISTICS | 옵티마이저용 일반 통계 |
| COMPUTE DELTA STATISTICS | 파일 스키핑용 Delta 통계 |

## 더 읽을거리
- [Databricks: Data skipping](https://docs.databricks.com/aws/en/delta/data-skipping) — 직접 읽음.
