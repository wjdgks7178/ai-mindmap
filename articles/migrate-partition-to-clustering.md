# 파티션에서 클러스터링으로 이전

> 기존 Hive 방식 파티션이나 Z-order 테이블을 Liquid Clustering으로 옮기는 방법. 두 방식은 **함께 쓸 수 없어** 이전이 필요하다.

## 쉽게 말하면
폴더로 나눠 두던 서류 정리법에서, 폴더 없이 라벨 기준으로 자동 정리하는 방식으로 갈아타는 것이다. 폴더 기준이던 열을 라벨 기준으로 그대로 옮기면 된다.

## 자세히
(Databricks 공식 문서 직접 확인.)
- 파티션 열 → 클러스터링 키로 사용.
- `ZORDER BY` 열 → 클러스터링 키로 사용. 둘 다 있었다면 둘 다 키로.
- 카디널리티를 줄이려 만든 **생성 열**은 원본 열을 키로 쓴다.
- DBR 18.1+ 변환 문법:
```sql
ALTER TABLE t REPLACE PARTITIONED BY WITH CLUSTER BY (p1, p2, c1, c2);
```
  `p1`·`p2`(파티션 열)는 계층 키가 되고 `c1`·`c2`는 일반 키가 된다. 계층 클러스터링은 DBR 17.1+의 `delta.liquid.hierarchicalClusteringColumns`.
- 주의: 클러스터링 테이블은 writer v7·reader v3 프로토콜이라 구형 클라이언트가 읽지 못하고 **다운그레이드가 안 된다**.
- 이전 뒤 [OPTIMIZE FULL](#optimize-full-recluster)로 기존 데이터를 재배치한다.

## 그림으로 보기
```mermaid
flowchart LR
  P["파티션 열"] --> K["클러스터링 키"]
  Z["ZORDER 열"] --> K
  G["생성 열"] -->|원본 열로 교체| K
  K --> O["OPTIMIZE FULL"]
```

## 예시
`PARTITIONED BY (event_date)` + `ZORDER BY (user_id)` 테이블 → `CLUSTER BY (event_date, user_id)`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 파티셔닝 | 폴더 단위 고정 분할 |
| 클러스터링 | 파일 배치를 유연하게 재조정, 파티션·ZORDER와 병용 불가 |

## 더 읽을거리
- [Databricks: Liquid clustering](https://docs.databricks.com/aws/en/delta/clustering) — 직접 읽음.
