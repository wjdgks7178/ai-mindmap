# 점별 손실 vs 쌍별 손실

> 추천·랭킹 학습의 두 접근. **점별(pointwise)** 은 아이템 하나의 점수·클릭 확률을 맞히고, **쌍별(pairwise)** 은 두 아이템 중 무엇이 더 위인지 순서를 맞힌다.

## 쉽게 말하면
점별은 각 학생의 점수를 정확히 맞히는 채점, 쌍별은 "A가 B보다 잘했나"만 맞히는 채점이다. 결국 순위가 중요하다면 쌍별이 목적에 더 가깝다.

## 자세히
(Wikipedia "Learning to rank" 기준)
- **점별**: 각 질의-문서 쌍을 따로 손실로 평가, 점수 f(x)를 **회귀**하거나 분류. 예: McRank, Pranking. 문서들을 서로 비교하지 않는다(위키가 단점을 명시하진 않음, 추론).
- **쌍별**: 두 문서 중 어느 쪽이 더 높아야 하는지 이진 분류. 손실은 **순위 뒤집힘(inversion)** 의 수와 크기를 반영. RankNet은 P(u가 v보다 위) = σ(f(u)−f(v)). 지표(NDCG 등)와는 다른 손실이라 LambdaRank는 교환 시 지표 변화량을 곱한다.
- **리스트별**: 평가 지표(NDCG·MAP)를 직접 최적화(SoftRank, ListNet…). 연속 근사가 필요해 어렵다. 위키는 대규모 벤치마크에서 리스트별이 쌍별·점별보다 나은 경우가 많다고 서술.
- **추천 예**: 점별 — 암묵적 피드백 신뢰도 가중 회귀([신뢰도 가중 ALS](#confidence-weighted-als)), 클릭 확률 로지스틱. 쌍별 — [BPR 손실](#bpr-loss).
- **선택 팁(해석)**: 클릭 확률 자체가 필요하면 점별(보정 쉬움), 상위 순위만 중요하면 쌍별/리스트별.

## 그림으로 보기
```mermaid
flowchart LR
    P["점별: s(u,i) ≈ r"] --> L1["회귀·교차 엔트로피"]
    Q["쌍별: s(u,i) > s(u,j)"] --> L2["−ln σ(s_i − s_j)"]
    R["리스트별: NDCG 근사"] --> L3["리스트 손실"]
```
```mermaid
flowchart TD
    A["점수 보정 필요"] --> B["점별"]
    C["순위가 핵심"] --> D["쌍별/리스트별"]
```

## 예시
```python
loss_point = F.binary_cross_entropy_with_logits(s, y)
loss_pair  = -F.logsigmoid(s_pos - s_neg).mean()
```

## 헷갈리는 것과 비교
| 방식 | 대상 | 예 |
|---|---|---|
| 점별 | 개별 점수 | 로지스틱, WRMF |
| 쌍별 | 쌍의 순서 | BPR, RankNet |
| 리스트별 | 전체 순위·지표 | ListNet |

## 더 읽을거리
- [Learning to rank (Wikipedia)](https://en.wikipedia.org/wiki/Learning_to_rank) — 세 접근.
- [BPR (arXiv 1205.2618)](https://arxiv.org/abs/1205.2618) — 쌍별 추천 손실.
