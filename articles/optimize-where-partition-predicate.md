# OPTIMIZE의 WHERE 파티션 조건

> OPTIMIZE에 **파티션 조건**을 붙여 테이블의 일부 구간만 압축하는 문법.

## 쉽게 말하면
도서관 전체 정리 대신 "이번 주에 들어온 책 칸만" 정리하는 것이다. 시간과 비용이 줄어든다.

## 자세히
(Databricks OPTIMIZE 문서 직접 확인.)
- 문법: `OPTIMIZE table_name WHERE date >= '2022-11-18'`.
- 조건은 **파티션 열**에 대한 것이어야 한다(문서 예시 기준).
- 최근 데이터만 자주 쓰이고 옛 파티션은 이미 정리된 테이블에서 효율적이다.
- [bin-packing](#bin-packing-compaction)이 멱등이라 이미 정리된 구간을 다시 해도 변화는 없지만, 읽기 비용은 든다.

## 그림으로 보기
```mermaid
flowchart TD
  T["테이블: 날짜 파티션"] --> P{"WHERE date >= 지정일"}
  P -->|해당| O["압축 실행"]
  P -->|이전| S["건드리지 않음"]
```

## 예시
```sql
OPTIMIZE sales WHERE date >= '2026-12-01';
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| WHERE 조건 | 일부 파티션만 |
| [OPTIMIZE FULL WHERE](#optimize-full-where) | 클러스터링 재정리를 범위 한정 |

## 더 읽을거리
- [Databricks: OPTIMIZE](https://docs.databricks.com/aws/en/delta/optimize) — 직접 읽음.
