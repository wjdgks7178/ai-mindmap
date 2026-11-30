# 코퍼스별 스코어링 프로필

> 한 검색 색인에 시간에 민감한 문서(뉴스·가격표·공지)와 시간에 무관한 문서(원리·규정)가 섞여 있으면, **신선도 부스트를 모든 쿼리·문서에 일괄 적용하지 않고** 문서군이나 쿼리 유형별로 **별도 스코어링 프로필**을 두고 필요한 곳에만 쓴다. Azure AI Search는 색인에 최대 100개 프로필을 두되 쿼리마다 하나만 지정할 수 있다.

## 쉽게 말하면
서점에서 "이번 주 신간 코너"에는 날짜 가점을 주지만 "고전 코너"에는 날짜 가점을 주지 않는다. 한 가지 진열 규칙을 모든 책장에 적용하면 고전이 계속 뒤로 밀린다. 코너마다 규칙을 따로 두어야 한다.

## 자세히
출처: Microsoft Learn "Add scoring profiles"(2026-11 갱신본, 직접 읽음). 문서군별 프로필 운영 방식은 이 문서의 기능을 조합한 설계 제안이다.
- **프로필의 개수와 선택(문서)**: 색인 안에 **최대 100개**의 스코어링 프로필을 둘 수 있고, **쿼리 하나에는 프로필 하나만** 지정한다. 쿼리에서 `scoringProfile` 파라미터로 고르며(예: `"scoringProfile": "geo"`), 색인 정의에 `defaultScoringProfile`을 둘 수 있다.
- **재색인 불필요**: 스코어링 프로필은 색인 JSON 정의에서 추가·수정·삭제할 수 있고 **색인 재구축이 필요 없어** 색인된 문서에 영향이 없다. 실험하기 쉽다.
- **freshness 함수**: `Edm.DateTimeOffset` 필드에 적용하고 `boostingDuration`(예: `P30D`)과 `interpolation`(linear 등)을 정한다. 신선도와 거리는 magnitude 기반 점수의 특수 경우다.
- **함수 집계**: 한 프로필에 함수를 여러 개 둘 수 있고(random 제외), `functionAggregation`으로 합산 방식(기본 sum, average·minimum·maximum·firstMatching)을 정한다. 프리뷰로 `product`가 소개되며 모든 함수에서 높은 점수를 받은 문서를 우선하고 하나라도 약하면 억제한다.
- **프로필을 나누는 설계(제안)**
  1. **쿼리 의도별**: "최근 변경", "최신 가격" 같은 질의는 `freshnessBoost` 프로필, 원리·정의 질의는 신선도 없는 `default` 프로필.
  2. **문서군별**: 색인에 `doc_type`(news / policy / reference)을 두고, 시간 민감 문서군에만 freshness가 작동하도록 날짜 필드를 해당 문서군에만 채우거나, 문서군마다 색인을 분리한다. 날짜가 없는 문서가 감쇠를 받지 않는 문제는 [날짜 누락 감쇠 함정](#decay-missing-date-pitfall) 참고.
  3. **프로필 이름 규칙**: `fresh30_linear`, `fresh365_quadratic` 처럼 창과 곡선을 이름에 넣어 A/B 테스트에 쓴다.
  4. **평가**: 질의 집합을 "시간 민감"과 "시간 무관"으로 나눠 프로필별 nDCG나 정답 순위를 비교한다.
- **한계**: 쿼리당 하나만 쓸 수 있어, 한 쿼리가 두 문서군을 동시에 다룰 때는 하나의 프로필 안에서 함수를 조합하거나 쿼리를 나눠 날리고 결과를 합쳐야 한다.

## 그림으로 보기
```mermaid
flowchart TD
  Q["사용자 질의"] --> R{"질의 유형?"}
  R -->|"시간 민감: 최신·가격·공지"| F["scoringProfile = fresh30"]
  R -->|"시간 무관: 원리·규정"| D["scoringProfile = default(신선도 없음)"]
  F --> S["검색 결과"]
  D --> S
```
```mermaid
flowchart LR
  I["색인 1개"] --> P["프로필 최대 100개"]
  P --> U["쿼리마다 1개 선택"]
```

## 예시
```json
"scoringProfiles": [
  { "name": "fresh30",
    "functions": [{ "type": "freshness", "fieldName": "lastUpdated",
                    "boost": 3, "interpolation": "linear",
                    "freshness": { "boostingDuration": "P30D" } }] }
]
```
```http
POST /indexes/docs/docs/search
{ "search": "배송 정책 변경", "scoringProfile": "fresh30" }
```
- 교육 활용: 같은 질의 3개(최신성 필요/불필요)에 두 프로필을 적용해 결과 순서 변화를 표로 정리한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스코어링 프로필 | 색인에 정의된 점수 조정 규칙 묶음 |
| 시맨틱 랭킹 | 별도 재랭킹 단계, 프로필 이후 또는 마지막 단계로 쓸 수 있음 |
| `defaultScoringProfile` | 쿼리가 지정하지 않을 때 적용되는 기본 프로필 |
| [Azure 신선도 정책](#azure-freshness-policy) | freshness 함수의 구성 요소 |

## 더 읽을거리
- [Add scoring profiles (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/search/index-add-scoring-profiles) — 프로필 개수·선택·함수 집계(직접 읽음).
