# 설명 효과 사용자 연구

> 추천 설명이 **신뢰·이해도·결정 품질** 같은 목표를 실제로 높이는지 사람 참가자로 측정하는 실험. 목표별로 서로 다른 지표를 써야 한다.

## 쉽게 말하면
약 설명서를 새로 썼다면 "읽기 쉬워 보이나?"(만족)와 "읽고 약을 제대로 먹었나?"(효과)는 다른 질문이다. 설명을 평가할 때도 무엇을 높이려는지부터 정하고 그에 맞는 방법으로 잰다.

## 자세히
(Tintarev & Masthoff, RecSys 2007 "Effective explanations of recommendations: user-centered design", Table 1 설명 기준)
- **설명의 목표(aims)**: 효과성(Effectiveness: 좋은 결정을 돕기), 설득력(Persuasiveness), 신뢰(Trust), 투명성, 조정 가능성(Scrutability: 틀렸다고 알려 주기), 효율성(Efficiency: 더 빨리 결정), 만족. 7개 목표를 모두 최적화하기는 어려워 평가는 **어느 목표를 겨냥하는지** 밝혀야 한다.
- **측정법 예**:
  - 효과성: 추천 아이템을 소비하기 **전과 후의 선호(평가)** 를 비교. 설명 후 기대와 실제 만족의 차이가 작을수록 효과적.
  - 설득력: 설명이 **아이템을 선택·시청할 가능성**에 주는 영향(Herlocker 등은 21개 설명 인터페이스를 "영화를 극장에서 볼 가능성"으로 비교).
  - 효율성: 결정까지 걸린 시간.
  - 신뢰·만족: 설문.
- **설계 포인트**: 설명 유무 통제 조건, 제시 순서 무작위화(일반 실험 설계), 설명 길이·형식 비교.
- **주의**: 설득력이 높다고 효과성이 높은 것은 아니다. 설득력만 올리는 설명은 사용자를 오도할 수 있다([설득형 설명의 위험](#persuasive-explanation-risk)).
- Zhang & Chen 설문도 초기 연구가 사용자 연구로 7개 설명 목표를 평가했다고 정리한다.

## 그림으로 보기
```mermaid
flowchart LR
    G["목표 선택: 효과성/설득력/신뢰..."] --> M["지표 선택"] --> E["참가자 실험: 설명 있음 vs 없음"] --> R["결과 비교"]
```
```mermaid
flowchart TD
    A["설명 전 평가"] --> B["아이템 소비"] --> C["설명 후 평가"] --> D["차이로 효과성 측정"]
```

## 예시
영화 추천 설명 두 가지(장르 기반 vs 비슷한 사용자 기반)를 두 집단에 보여 주고, 영화를 보기 전 기대 점수와 본 후 만족 점수의 차이, 선택까지 걸린 시간을 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 효과성 | 소비 후 결정이 좋았나 |
| 설득력 | 선택하게 만들었나 |
| 만족 | 설명 자체가 마음에 드나 |
| [설명의 충실성](#explanation-faithfulness-explainable) | 설명이 실제 이유와 맞나(사용자 연구로는 직접 못 잼) |

## 더 읽을거리
- [Tintarev & Masthoff, Effective explanations of recommendations (RecSys 2007)](https://www.macs.hw.ac.uk/~dwcorne/ACMRecSys07/p203-tintarev.pdf) — 목표와 측정 예.
- [Explainable Recommendation: A Survey and New Perspectives](https://arxiv.org/html/1804.11192v6) — 사용자 연구 사례.
