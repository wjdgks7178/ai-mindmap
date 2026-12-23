# Thompson Sampling 질문 선택

> 선호에 대한 불확실한 믿음(사후분포)에서 **한 번 샘플을 뽑고, 그 샘플이 맞다고 가정했을 때 가장 좋은 질문**을 하는 방식. 불확실한 곳을 자연스럽게 더 묻게 되어 탐색과 활용이 균형을 이룬다.

## 쉽게 말하면
"이 손님은 아마 매운 걸 좋아할 것 같기도 하고 아닐 수도 있다." 그 믿음 속에서 이번 한 번은 "좋아한다"는 쪽으로 가정하고 행동해 본다. 답을 들으면 믿음이 바뀌고, 다음 번엔 다른 가정으로 시도한다.

## 자세히
위키백과 "Thompson sampling" 및 PEBOL 초록.
- **알고리즘(위키)**: 가능도·사전분포·과거 관측을 갖고 사후를 갱신 → 매 라운드 사후에서 매개변수 θ*를 샘플 → θ* 하에서 기대 보상이 최대인 행동 선택. 사후 전체 계산이 비싸면 근사 샘플링을 쓴다.
- **역사**: William R. Thompson, 1933. 밴딧에서의 수렴 증명 1997, MDP 적용 2000, 문맥 밴딧 점근 결과 2011. A/B 테스트·온라인 광고에 널리 쓰인다.
- **탐색-활용**: UCB와 함께 "낙관적" 방법. 불확실한 행동도 샘플에 따라 시도되고, 증거가 쌓이면 사후가 좁아져 최선에 집중(위 설명은 위키가 명시하지 않은 요약).
- **대화형 추천에서(PEBOL, arXiv 2405.00981, 초록 확인)**: 자연어 선호 도출을 베이지안 최적화로 보고, 사용자 발화와 항목 설명 사이 NLI로 신념을 갱신한다. Thompson Sampling과 UCB가 **다음에 무엇을 물을지** 정하고 그 선택이 LLM의 질문 생성을 이끈다. 시뮬레이션에서 10턴 후 MRR@10이 최대 0.27(가장 좋은 단일 LLM 기준선 0.17). 실사용자가 아닌 통제된 시뮬레이션 결과다.
- 같은 맥락에서 Christakopoulou 외의 대화형 추천 논문이 "일반화된 Thompson sampling"으로 질문을 고른다고 검색 결과로 확인했으나 본문은 열지 못했다.

## 그림으로 보기
```mermaid
flowchart LR
    B["선호 사후분포"] --> S["샘플 하나 뽑기"]
    S --> Q["샘플 기준 최선 질문"]
    Q --> A["사용자 답"]
    A --> B
```
```mermaid
flowchart TD
    U["불확실한 선호"] --> X["샘플이 다양 → 여러 질문 시도"]
    K["확신이 커짐"] --> Y["샘플이 비슷 → 한 방향 집중"]
```

## 예시
```python
import numpy as np
alpha = np.ones(5); beta = np.ones(5)       # 속성 5개에 대한 "좋아함" Beta 믿음
theta = np.random.beta(alpha, beta)         # 사후에서 샘플
ask = int(np.argmax(theta))                 # 샘플 기준 가장 유망한 속성을 질문
```
(개념 코드. 실제 질문 가치는 정보량 등으로 정의해야 한다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Thompson Sampling | 사후 샘플로 확률적 선택 |
| UCB | 신뢰 상한으로 결정적 선택 |
| [GBS](#generalized-binary-search) | 확률 질량을 반으로 나누는 결정적 질문 |

## 더 읽을거리
- [Thompson sampling — Wikipedia](https://en.wikipedia.org/wiki/Thompson_sampling) — 알고리즘·역사(열어 확인).
- [Bayesian Optimization with LLM-Based Acquisition Functions for NL Preference Elicitation (arXiv 2405.00981)](https://arxiv.org/abs/2405.00981) — PEBOL 초록.
