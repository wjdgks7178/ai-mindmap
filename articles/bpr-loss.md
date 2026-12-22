# BPR 손실

> 사용자 u에게 **본 아이템 i의 점수가 안 본 아이템 j의 점수보다 높도록** 하는 쌍별 순위 손실. 암묵적 피드백에서 랭킹을 직접 최적화한다.

## 쉽게 말하면
시험 점수를 맞히는 대신 "A가 B보다 높다"는 순서만 맞히게 하는 채점이다. 추천은 어차피 순서가 중요하다.

## 자세히
(Rendle 등, arXiv 1205.2618 초록 및 일반 정의)
- **BPR-Opt**: 베이즈 분석에서 유도한 최대 사후 추정 기준. MF·적응형 kNN 등에 적용 가능한 범용 최적화 기준(초록).
- **손실(일반 정의, 해석)**: L = −Σ ln σ(x̂_uij) + λ‖Θ‖², x̂_uij = 점수(u,i) − 점수(u,j). σ는 시그모이드.
- **학습**: 쌍 (u, i, j)를 부트스트랩 샘플링하는 SGD. 안 본 항목 j를 어떻게 뽑느냐가 중요([균등 vs 인기도 표집](#uniform-vs-popularity-sampling)).
- **한계**: 안 본 것을 모두 덜 선호한다고 가정 → [거짓 음성](#false-negatives-recsys).
- **병렬화**: 희소 갱신이라 [Hogwild!](#hogwild-sgd)와 궁합이 좋다(해석).
- 관련 가정은 [BPR 쌍별 선호 가정](#bpr-pairwise-assumption).

## 그림으로 보기
```mermaid
flowchart LR
    T["(u, i, j) 샘플"] --> D["x̂ = s(u,i) − s(u,j)"] --> L["−ln σ(x̂)"] --> G["경사 갱신"]
```
```mermaid
flowchart TD
    A["x̂ 큼 (i가 확실히 높음)"] --> B["손실 작음"]
    C["x̂ 작거나 음수"] --> D["손실 큼"]
```

## 예시
```python
x = (u_emb * i_pos).sum(-1) - (u_emb * i_neg).sum(-1)
loss = -torch.nn.functional.logsigmoid(x).mean()
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| BPR | 쌍별 순위 |
| [신뢰도 가중 ALS](#confidence-weighted-als) | 점별 가중 회귀 |
| 교차 엔트로피(점별) | 클릭 확률 |

## 더 읽을거리
- [BPR (arXiv 1205.2618)](https://arxiv.org/abs/1205.2618) — 초록.
