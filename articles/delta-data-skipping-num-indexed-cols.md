# dataSkippingNumIndexedCols

> Delta 테이블에서 **몇 번째 열까지 파일별 통계(min·max 등)를 수집할지** 정하는 테이블 속성. 기본값은 앞에서 32개 열.

## 쉽게 말하면
도서관 책마다 "가장 앞 글자·가장 뒤 글자" 카드를 붙여 두면 필요 없는 서가를 건너뛸 수 있다. 하지만 카드는 앞쪽 32개 항목에만 붙인다. 자주 찾는 항목이 33번째라면 카드가 없어 건너뛰기를 못 한다.

## 자세히
(Databricks 공식 문서 직접 확인.)
- `delta.dataSkippingNumIndexedCols`: 통계를 모을 열 수. **열 순서가 중요**하며 기본은 처음 32개.
- `delta.dataSkippingStatsColumns`(DBR 13.3 LTS+): 열 이름 목록을 직접 지정. 이 값이 `NumIndexedCols`보다 우선한다. Iceberg 테이블은 `iceberg.dataSkippingStatsColumns`.
```sql
ALTER TABLE t SET TBLPROPERTIES('delta.dataSkippingStatsColumns' = 'col1, col2, col3');
```
- 속성을 바꿔도 **기존 통계는 재계산되지 않고** 이후 쓰기에만 적용된다. 재계산은 [ANALYZE](#analyze-compute-delta-statistics).
- 팁: 필터에 자주 쓰는 열을 앞쪽에 두거나 목록으로 지정하고, 긴 문자열 열은 빼는 편이 낫다([긴 문자열 잘림](#long-string-stats-truncation)).

## 그림으로 보기
```mermaid
flowchart LR
  W["데이터 쓰기"] --> S["앞 32개 열 통계 수집"]
  S --> Q["질의 필터"]
  Q --> K["통계로 무관한 파일 건너뜀"]
  X["33번째 이후 열"] --> N["통계 없음 → 못 건너뜀"]
```

## 예시
조회 조건이 `event_date`, `customer_id`인데 이 열이 40번째 이후라면, `dataSkippingStatsColumns`에 두 열을 지정한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NumIndexedCols | 앞에서 N개 열 |
| StatsColumns | 이름으로 지정, 우선 적용 |

## 더 읽을거리
- [Databricks: Data skipping](https://docs.databricks.com/aws/en/delta/data-skipping) — 직접 읽음.
