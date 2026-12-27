# 크기 지수 α 유사도

> 추천·검색의 점수를 `s(q,x) = ‖q‖^α · ‖x‖^α · cos(q,x)` 로 계산해, 임베딩 **길이(노름)** 의 영향을 α(0~1) 하나로 조절하는 유사도 변형. α=1이면 내적, α=0이면 코사인이다.

## 쉽게 말하면
오디션 심사에서 "실력(방향이 맞는 정도)"과 "팬 수(길이)"를 함께 점수에 넣는다고 하자. 팬 수를 그대로 곱하면 유명한 사람이 항상 이긴다. 팬 수에 제곱근처럼 지수를 줘서 영향을 줄이면, 실력이 뒤에서 승부를 가른다. α는 "팬 수를 얼마나 반영할지"를 정하는 다이얼이다.

## 자세히
- **식**: 내적은 `q·x = ‖q‖‖x‖cos(q,x)`이다. 여기서 노름 부분에만 지수 α를 붙인 것이 `‖q‖^α‖x‖^α cos(q,x)`이다. Google 추천 시스템 강의(Machine Learning Crash Course, 직접 읽음 2026-12)는 α를 (0, 1) 범위 값으로 소개한다. 값이 작을수록 노름 영향이 약해져 코사인에 가까워지고, 크면 내적에 가깝다.
- **왜 필요한가(강의 설명)**: 자주 본 항목은 노름이 큰 임베딩을 갖는 경향이 있어 내적은 인기 항목을 유리하게 만든다. 인기를 반영하고 싶을 때는 장점이지만 인기 항목이 추천을 독점할 수 있다. 반대로 학습 중 거의 갱신되지 않은 희귀 항목이 큰 초기 노름을 가지면 엉뚱하게 상위에 오를 수 있어, 초기화와 정규화(regularization)로 막으라고 안내한다.
- **최근 연구(2026 arXiv 프리프린트, 초록 확인, 재현 전)**: 코사인 기반 손실로 학습해도 임베딩 노름이 커질 수 있고, 항목 빈도와 노름이 양의 상관을 보여 내적 서빙에서 인기 편향이 생긴다고 한다(arXiv:2612.08068, 2611.09294). 노름을 아예 지우는 대신 α로 부분 반영하는 것이 절충안이 될 수 있으나, α를 쓴 효과를 직접 검증한 결과는 이번에 찾지 못했다.
- **α 고르기**: 정답은 없다. 오프라인에서 α를 0, 0.25, 0.5, 0.75, 1로 바꿔 가며 recall@K와 인기 항목 비율(상위 K 중 head 항목 비중)을 함께 본다. 이 절차는 실무 관행을 풀어 쓴 제안이다.

## 그림으로 보기
```mermaid
flowchart LR
  A["α = 0"] --> B["코사인<br/>방향만"]
  C["0 < α < 1"] --> D["노름 부분 반영<br/>인기 영향 완화"]
  E["α = 1"] --> F["내적<br/>방향 × 길이"]
```
```mermaid
flowchart TD
  Q["질의 임베딩 q"] --> S["점수 s(q,x)"]
  X["항목 임베딩 x"] --> S
  S --> N["노름 항: ‖q‖^α ‖x‖^α"]
  S --> C["방향 항: cos(q,x)"]
  N --> R["순위"]
  C --> R
```

## 예시
```python
import numpy as np
def score(q, x, alpha):
    nq, nx = np.linalg.norm(q), np.linalg.norm(x)
    cos = q @ x / (nq * nx)
    return (nq ** alpha) * (nx ** alpha) * cos

q = np.array([1.0, 0.0])
popular = np.array([4.0, 3.0])   # 노름 5, 방향 약간 어긋남
niche   = np.array([1.0, 0.1])   # 노름 약 1, 방향 거의 일치
for a in (0, 0.5, 1):
    print(a, score(q, popular, a), score(q, niche, a))
```
α=0이면 방향이 거의 맞는 niche가 이기고, α=1이면 노름이 큰 popular가 이긴다. α=0.5에서는 둘의 차이가 줄어든다. 직접 돌려 순위가 뒤집히는 α를 확인해 보자.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [코사인과 내적](#cosine-vs-dot-product) | α 유사도는 둘 사이를 잇는 연속 다이얼 |
| [내적의 인기 편향](#dot-product-popularity-bias) | α가 완화하려는 문제 |
| [노름 지수 α](#alpha-norm-exponent) | 같은 개념을 일반적으로 부르는 이름 |
| 임베딩 정규화 | 길이를 1로 고정(α=0과 같은 순위) |

## 더 읽을거리
- [Recommendation: Candidate Generation (Google ML Crash Course)](https://developers.google.com/machine-learning/recommendation/overview/candidate-generation) — 유사도 선택과 α 공식 설명(직접 읽음).
- [Theoretical Grounds for Popularity Bias in Two-Tower Models Trained with Cosine-Based Loss (arXiv:2612.08068)](https://arxiv.org/abs/2612.08068) — 노름 성장과 인기 편향 초록(직접 읽음).
- [Orthogonal Norm Growth in Two-Tower Retrieval (arXiv:2611.09294)](https://arxiv.org/abs/2611.09294) — 정규화 순위와 raw-dot 순위 비교 초록(직접 읽음).
