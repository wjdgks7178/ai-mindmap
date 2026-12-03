# PACELC 정리

> **PACELC**는 CAP를 보완한 설명 틀이다. "네트워크 분할(P)이 있으면 가용성(A)과 일관성(C) 중 무엇을 고르나, 아니면(Else, E) 평상시에는 지연(L)과 일관성(C) 중 무엇을 고르나"를 한 문장으로 묻는다. Daniel Abadi(2012)가 제안했다.

## 쉽게 말하면
쌍둥이 매장 두 곳이 재고를 맞추는 상황이다. 통화선이 끊긴 날(분할)엔 "판매를 멈출까(일관성), 각자 팔까(가용성)"를 고르게 된다. 그런데 **통화선이 멀쩡한 평상시에도** 매번 상대 매장에 확인 전화를 걸어 재고를 맞추면 손님이 오래 기다린다(지연). 확인을 줄이면 빠르지만 재고가 잠깐 틀릴 수 있다. CAP는 끊긴 날만 이야기하고, PACELC는 평상시의 이 고민까지 다룬다.

## 자세히
(Abadi, 「Consistency Tradeoffs in Modern Distributed Database System Design」, IEEE Computer, 2012년 2월호 PDF를 직접 읽음.)
- **핵심 주장(논문)**: CAP가 현대 분산 DB 설계에 미치는 영향은 흔히 인식되는 것보다 **제한적**이다. CAP는 **특정 종류의 장애가 있을 때**만 제약을 말하고 평상시 시스템 능력은 제약하지 않는다. 그런데 **일관성과 지연 사이의 절충**은 복제된 시스템에서 **항상** 존재하고, 광역망(WAN) 복제에서 더 커진다. 따라서 일관성을 낮춘 설계 결정은 CAP보다 **런타임 지연** 때문인 경우가 많다고 논문은 결론짓는다.
- **PACELC의 정의(논문)**: "**분할(P)**이 있으면 가용성(A)과 일관성(C)을 어떻게 절충하는가; **그렇지 않으면(E)**, 정상 동작 중 지연(L)과 일관성(C)을 어떻게 절충하는가." 지연/일관성 절충(ELC)은 **데이터를 복제하는 시스템에만** 적용된다. 복제하지 않으면 장애나 과부하 노드 때문에 가용성 문제가 생기는데, 이는 극단적인 지연의 한 사례이므로 ELC가 "복제할 것인가"라는 선택까지 포함한다.
- **시스템 분류(논문)**: Dynamo·Cassandra·Riak 기본 설정은 **PA/EL**(분할 시 일관성을 포기하고 가용성, 평상시엔 낮은 지연을 위해 일관성 포기). 사용자가 `R + W`를 늘려 ELC 절충을 바꿀 수 있으나 `R + W > N`이어도 Gilbert·Lynch가 정의한 완전한 일관성은 얻지 못한다. 완전 ACID인 VoltDB/H-Store와 Megastore는 **PC/EC**(일관성을 포기하지 않고 가용성·지연 비용을 지불), BigTable·HBase도 PC/EC. MongoDB는 **PA/EC**로 분류한다. PNUTS는 평상시 지연을 위해 일관성을 낮추고(ELC에서 L), 분할 시 마스터가 소수 쪽에 갇히면 갱신을 **불가능하게** 두므로 기본이 **PC/EL**에 가깝다는 것이 논문의 지적이다(논문은 PNUTS 기본 설정을 CP라고 쓴다).
- **RAG와의 관계(해석)**: 원본→색인 동기화에서 **빠른 반영(지연)**과 **정확한 일관성**을 함께 얻기는 어렵다. 즉시 반영을 원하면 쓰기 지연·비용이 늘고, 비동기 동기화는 [불일치 창](#inconsistency-window)을 남긴다. 평상시(E)의 이 절충을 의식적으로 정하는 것이 신선도 SLA 설계의 출발점이다.
- **오해 주의**: PACELC는 시스템에 "라벨"을 붙이는 틀이지 성능 측정치가 아니다. 같은 시스템도 설정에 따라 위치가 바뀐다.

## 그림으로 보기
```mermaid
flowchart TD
  S["분산·복제 시스템"] --> P{"네트워크 분할?"}
  P -->|"예(P)"| AC["가용성(A) vs 일관성(C)"]
  P -->|"아니오(E)"| LC["지연(L) vs 일관성(C)"]
```
```mermaid
flowchart LR
  D["Dynamo·Cassandra·Riak<br/>PA/EL"] --- M["MongoDB<br/>PA/EC"]
  M --- V["VoltDB·BigTable·HBase<br/>PC/EC"]
```

## 예시
| 시스템(논문 분류) | 분할 시 | 평상시 |
|---|---|---|
| Dynamo·Cassandra·Riak(기본) | A | L |
| MongoDB | A | C |
| VoltDB/H-Store·BigTable·HBase | C | C |
- 업무 장면: 문서 변경을 검색 색인에 비동기로 반영하는 설계는 평상시 낮은 지연(L)을 택한 것이고, 그 대가로 짧은 불일치 창이 생긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CAP | 분할이 있을 때의 제약만 말함 |
| PACELC | 분할 + 평상시 지연·일관성 절충까지 포함 |
| [제한적 낡음](#bounded-staleness) | 일관성을 K 버전·T 시간으로 제한하는 중간 선택지 |
| [확률적 제한 낡음(PBS)](#probabilistically-bounded-staleness) | 최종 일관성이 얼마나 빨리 수렴하는지 측정 |

## 더 읽을거리
- [Consistency Tradeoffs in Modern Distributed Database System Design (Abadi, 2012)](http://www.cs.umd.edu/~abadi/papers/abadi-pacelc.pdf) — PACELC 원 논문(직접 읽음).
