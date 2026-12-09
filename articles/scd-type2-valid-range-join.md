# Type 2 유효 구간 조인

> 천천히 변하는 차원(SCD) Type 2 테이블은 값이 바뀔 때마다 새 행을 만들고 `valid_from`·`valid_to`로 유효 기간을 적는다. 사건 시각이 어느 구간에 속하는지 보고 그 시점의 값을 붙이는 SQL 조인이다.

## 쉽게 말하면
이사 이력 장부에 "2024-01-01~2025-06-30: 서울, 2025-07-01~: 부산"이 적혀 있다고 하자. "2025년 3월 주문 때 고객 주소는?"을 물으면 3월이 속한 줄(서울)을 찾아야 한다. 현재 주소(부산)만 보면 과거 주문의 지역 통계가 틀린다.

## 자세히
- **Type 2 방식(Kimball 기법 요약)**: 차원 속성이 바뀌면 새 행을 추가한다. 한 멤버가 여러 행을 가지므로 기본 키는 자연 키만으로 부족하며 새 대리 키(surrogate key)가 부여된다. 각 행에는 최소 세 열이 필요하다: 유효 시작 일시, 유효 종료 일시, 현재 행 표시. 팩트 테이블은 갱신 시점부터 다음 변경 때까지 그 대리 키를 쓴다.
- **유효 구간 조인 SQL(일반 패턴)**:
```sql
SELECT o.order_id, o.order_ts, c.region
FROM orders o
JOIN customer_dim c
  ON o.customer_id = c.customer_id
 AND o.order_ts >= c.valid_from
 AND o.order_ts <  c.valid_to;   -- 현재 행은 valid_to = '9999-12-31'
```
  구간은 반개방(`>= from`, `< to`)으로 써서 경계 시각의 중복 매칭을 막는다.
- **ML 특징에서의 용도**: 사용자 등급·소속처럼 변하는 속성을 예측 시점 값으로 붙이면 누수를 막는다([포인트 인 타임 조인](#point-in-time-join)). ASOF 조인이 "가장 가까운 이전 값"을 고른다면 구간 조인은 "그 시점이 속한 구간"을 고른다([ASOF 조인 SQL](#asof-join-sql)).
- **함정**: ① 구간이 겹치거나 틈이 있으면 행이 중복·누락된다. 한 엔티티에 대해 구간이 연속·비중복인지 점검하는 쿼리를 둔다. ② 현재 행의 `valid_to`를 NULL로 두면 조건이 복잡해지므로 먼 미래 날짜를 쓰는 방식이 흔하다. ③ 유효 시각이 이벤트 시각인지 적재 시각인지 정해야 한다([사건 시각 vs 적재 시각](#event-time-vs-ingestion-time)). ④ 소급 정정은 이력을 바꿔 [백필 누수](#backfill-leakage)를 만들 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
subgraph 고객 차원 Type 2
A["행1: 서울 / 2024-01 ~ 2025-06"]
B["행2: 부산 / 2025-07 ~ 9999"]
end
O["주문 2025-03"] -->|"구간 조건"| A
P["주문 2025-09"] -->|"구간 조건"| B
```

## 예시
- 고객 등급이 2025-07-01에 일반→VIP로 변경. 2025-05 주문에는 일반, 2025-08 주문에는 VIP가 붙는다. 이탈 예측 학습 데이터도 같은 규칙으로 만든다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SCD Type 1 | 값을 덮어씀, 이력 없음 |
| SCD Type 2 | 새 행 추가, 이력 보존 |
| [대리 키](#surrogate-key) | 변경 때마다 행에 붙는 인공 키 |
| [ASOF 조인](#asof-join-sql) | 구간 열 없이 최근 이전 값 선택 |

## 더 읽을거리
- [Kimball Group: Type 2 (SCD)](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-2/) — 새 행, 대리 키, 유효 시작·종료·현재 표시 열
