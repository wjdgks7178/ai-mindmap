# EXPLAIN 조각 유형

> Trino의 분산 실행 계획은 **조각(fragment)** 으로 나뉘고, 각 조각은 SINGLE·HASH·BROADCAST·SOURCE·ROUND_ROBIN 중 하나의 방식으로 노드에 배치된다.

## 쉽게 말하면
큰 작업을 공장 여러 라인에 나눠 줄 때, "한 곳에서만 마무리", "열쇠(해시)별로 분배", "모든 라인에 복사", "원재료가 있는 곳에서 바로 가공" 같은 배분 방식이 있다.

## 자세히
(Trino 공식 문서 직접 확인.)
- `EXPLAIN (TYPE DISTRIBUTED)`가 조각 단위로 쪼갠 계획을 보여 준다(기본 출력). 조각 경계는 노드 간 데이터 교환(exchange)이다.
- 조각 유형:
  - **SINGLE**: 한 노드에서 실행.
  - **HASH**: 고정된 수의 노드, 입력을 해시 함수로 분배.
  - **BROADCAST**: 고정된 수의 노드, 입력을 모든 노드에 전송.
  - **SOURCE**: 입력 스플릿을 읽는 노드에서 실행.
  - **ROUND_ROBIN**: 고정된 수의 노드, 순환 분배.
- 문서 예(`SELECT regionkey, count(*) FROM nation GROUP BY 1`): Fragment 0 [SINGLE]이 최종 출력, Fragment 1 [HASH]이 최종 집계, Fragment 2 [SOURCE]가 테이블 스캔과 부분 집계. `RemoteSource[n]`은 다른 조각에서 읽는 지점.
- JSON 형식은 버전 간 호환이 보장되지 않는다.

## 그림으로 보기
```mermaid
flowchart BT
  F2["조각 2 SOURCE: 스캔 + 부분 집계"] --> F1["조각 1 HASH: 최종 집계"]
  F1 --> F0["조각 0 SINGLE: 결과 출력"]
```

## 예시
조인 계획에서 작은 테이블이 BROADCAST 조각이면 모든 노드로 복제된다 → [BROADCAST 조인과 메모리](#broadcast-join-memory).

## 헷갈리는 것과 비교
| 유형 | 입력 분배 |
|---|---|
| SINGLE | 한 노드 |
| HASH | 해시로 나눔 |
| BROADCAST | 모두에게 복사 |
| SOURCE | 데이터가 있는 곳 |

## 더 읽을거리
- [Trino: EXPLAIN](https://trino.io/docs/current/sql/explain.html) — 직접 읽음.
