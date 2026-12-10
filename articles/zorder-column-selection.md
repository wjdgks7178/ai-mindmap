# Z-order 열 선택

> Z-order는 **필터에 자주 쓰는 고카디널리티 열**에 효과가 크고, **통계가 수집되지 않은 열에는 쓰지 말아야** 한다.

## 쉽게 말하면
도서관에서 사람들이 자주 찾는 분류 기준(많은 종류)으로 책을 모아 두면 효과가 크지만, 분류 카드(통계)가 없는 기준으로 모으면 소용없다.

## 자세히
(Databricks 데이터 스키핑 문서 직접 확인.)
- 문서: Z-order는 **쿼리 조건에 쓰이는 고카디널리티 열**에서 가장 잘 작동한다.
- **통계가 수집되지 않은 열에는 Z-order를 하지 말라**: 스키핑이 통계에 의존한다([통계 대상 열](#delta-data-skipping-num-indexed-cols)).
- Z-order는 **멱등이 아니며** 새 데이터가 없는 파티션에 다시 실행해도 효과가 없다.
- Databricks는 **새 테이블에 liquid clustering을 권장**하며 이는 ZORDER와 **함께 쓸 수 없다**.
```sql
OPTIMIZE events ZORDER BY (user_id);
```

## 그림으로 보기
```mermaid
flowchart TD
  C["후보 열"] --> F{"필터에 자주 사용?"}
  F --> H{"고카디널리티?"}
  H --> S{"통계 수집됨?"}
  S -->|모두 예| Z["Z-order 대상"]
```

## 예시
`user_id`·`event_ts`가 필터에 자주 쓰이고 통계가 있으면 후보. `country` 같은 저카디널리티는 파티션이나 클러스터링 키 후보.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 고카디널리티 + 필터 | Z-order에 적합 |
| 통계 없음 | 효과 없음 |

## 더 읽을거리
- [Databricks: Data skipping](https://docs.databricks.com/aws/en/delta/data-skipping) — 직접 읽음.
