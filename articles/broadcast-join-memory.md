# BROADCAST 조인과 메모리

> 작은 테이블을 **모든 워커 노드에 복제**해 조인하는 방식. 빠르지만 복제된 테이블이 각 노드 메모리에 들어가야 한다.

## 쉽게 말하면
작은 전화번호부를 직원 전원에게 한 권씩 나눠 주면 각자 바로 찾아볼 수 있다. 하지만 번호부가 너무 두꺼우면 책상에 안 올라간다. 그럴 땐 번호부를 구역별로 쪼개 담당자에게만 주는 방식(PARTITIONED)이 낫다.

## 자세히
(Trino 비용 기반 최적화 문서를 직접 읽었다.)
- **PARTITIONED**: 양쪽 테이블을 조인 키의 해시로 재분배. 느릴 수 있으나 훨씬 큰 조인이 가능. 합친 분산 메모리에만 들어가면 된다.
- **BROADCAST**: 빌드(오른쪽) 테이블을 모든 노드에 복제. 빌드 쪽이 프로브(왼쪽)보다 훨씬 작을 때 빠르다. 필터링된 빌드 테이블이 **각 노드의 메모리**에 들어가야 한다.
- 설정: 세션 `join_distribution_type`(AUTOMATIC 기본, BROADCAST, PARTITIONED). AUTOMATIC은 조인마다 비용으로 고른다.
- 복제 크기 상한: 기본 **100MB**(문서 설명), `join-max-broadcast-table-size` 또는 세션 `join_max_broadcast_table_size`로 조정. 통계를 잘못 추정해 나쁜 계획이 나오는 것을 막는 안전장치.
- 통계가 없으면 비용 계산이 안 되므로 [통계 수집](#analyze-compute-delta-statistics)이 중요하다. 이때 분배 방식이 어떻게 정해지는지는 문서에 명시돼 있지 않다.
- 확인은 [EXPLAIN 조각 유형](#explain-fragment-types)에서 BROADCAST 조각이 보이는지로.

## 그림으로 보기
```mermaid
flowchart LR
  S["작은 테이블"] -->|복제| N1["노드 1"]
  S -->|복제| N2["노드 2"]
  S -->|복제| N3["노드 3"]
  B["큰 테이블 조각들"] --> N1
  B --> N2
  B --> N3
```
```mermaid
flowchart TD
  Q{"작은 쪽이 노드 메모리에 들어가나?"} -->|예| BR["BROADCAST"]
  Q -->|아니오| PA["PARTITIONED (해시 재분배)"]
```

## 예시
고객 100만 행 팩트 ↔ 국가 코드 200행 → BROADCAST. 팩트 ↔ 팩트 조인 → PARTITIONED.

## 헷갈리는 것과 비교
| 방식 | 장점 | 한계 |
|---|---|---|
| BROADCAST | 재분배 없음, 빠름 | 작은 테이블만, 노드마다 메모리 |
| PARTITIONED | 큰 조인 가능 | 양쪽 셔플 비용 |

## 더 읽을거리
- [Trino: Cost-based optimizations](https://trino.io/docs/current/optimizer/cost-based-optimizations.html) — 직접 읽음.
- [Trino: Optimizer properties](https://trino.io/docs/current/admin/properties-optimizer.html) — join_reordering_strategy 확인.
