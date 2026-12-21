# 참신성 지표

> 추천된 항목이 **얼마나 드물고 사용자가 모를 법한가**를 재는 지표. 대표 정의는 항목이 선택될 확률의 로그 역수(−log₂ p), 즉 "정보량(놀라움)"이다.

## 쉽게 말하면
"모두가 아는 베스트셀러"를 추천받으면 놀랍지 않다. "아는 사람이 거의 없는 숨은 명작"을 추천받으면 놀랍다. 참신성은 이 "놀라움의 정도"를 숫자로 만든 것이며, 많은 사람이 고른 항목일수록 낮고 롱테일일수록 높다.

## 자세히
(Vargas & Castells, "Novelty and Diversity Metrics for Recommender Systems: Choice, Discovery and Relevance" 계열 논문 본문 확인)
- **인기 기반 항목 참신성**: 정보 이론의 자기정보(surprisal) −log p(i)를 쓴다. p(i)는 임의의 사용자가 항목 i를 **선택(picked)**할 확률로 해석한다. 값이 크면 롱테일 항목, 작으면 인기 상위 항목. 모든 사용자에게 같은 값이면 "일반 참신성", 대상 사용자의 프로필로 조건을 걸면 "사용자 상대 참신성".
- **발견(discovery) 기반 변형**: "임의 사용자가 그 항목을 **안다**"는 확률 p(known)로 정의한 참신성 1 − p(known) 또는 −log p(known). 극소수의 매우 참신한 항목과 다수의 적당히 참신한 항목 중 무엇을 선호할지에 따라 로그 형태를 고른다.
- **거리 기반**: 항목과 어떤 집합(사용자 프로필, 같은 추천 목록) 사이의 평균 또는 최소 거리. 후자가 [목록 내 다양성](#intra-list-diversity)과 이어진다.
- **목록 점수**: 목록 참신성 = 항목 참신성의 집계. 순위 할인(로그·선형)과 관련도를 곱하는 변형이 있어 위쪽 칸·관련 항목에 가중을 준다. 관련 없는 참신한 항목을 센다는 문제를 피하려는 장치다.
- **직접 계산한 장난감**(상호작용 비율: 인기 A 84.5%, 중간 B 14.1%, 롱테일 C 1.4%): −log₂ p = A 0.24, B 2.83, C 6.15. 목록 [A,A,B]의 평균 참신성 1.10, [C,B,C]는 5.04. 가상 데이터.
- **함정**(해석): 참신성만 높이면 아무도 안 좋아하는 항목을 추천하게 된다. 정확도·관련도와 같이 보고, 모든 사용자에게 추천된 항목은 참신성이 0이라는 점을 기억한다.

## 그림으로 보기
```mermaid
flowchart LR
    P["항목이 선택될 확률 p(i)"] --> N["참신성 = −log₂ p(i)"]
    N --> H["p 작음 → 큰 값<br/>롱테일"]
    N --> L["p 큼 → 작은 값<br/>인기 항목"]
```
```mermaid
flowchart TD
    IN["항목 참신성 모델"] --> A["인기 기반"]
    IN --> B["발견 기반"]
    IN --> C["거리 기반"]
    A & B & C --> AG["목록 점수 = 집계<br/>순위 할인·관련도 가중"]
```

## 예시
```python
import math
novelty = lambda count, total: -math.log2(count / total)
list_novelty = sum(novelty(c[i], total) for i in rec_list) / len(rec_list)
```
대시보드에서 "평균 참신성"을 정확도와 같은 화면에 두어 올릴 때 정확도가 얼마나 떨어지는지 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 참신성 | 항목이 드문가·모르는 것인가 |
| 다양성 | 목록 안 항목이 서로 다른가 |
| 세렌디피티 | 참신하면서 **유용**한가 |
| [카탈로그 커버리지](#catalog-coverage-metric) | 전체 카탈로그 사용 폭 |

## 더 읽을거리
- [Novelty and Diversity Metrics for Recommender Systems (Vargas & Castells, UAM 저장소)](https://repositorio.uam.es/server/api/core/bitstreams/7a52ebbc-112f-4909-be12-c7bee8513ef0/content) — 항목 참신성 모델 식(인기·발견·거리).
- [Rank and Relevance in Novelty and Diversity Metrics (RecSys 2011)](https://dl.acm.org/doi/10.1145/2043932.2043955) — 순위·관련도 반영 변형(접속 제한, 존재만 확인).
