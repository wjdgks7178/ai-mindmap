# 균등 vs 인기도 기반 음성 추출

> 안 본 아이템에서 음성을 뽑는 분포 선택: **균등**(모두 같은 확률)은 단순·견고하지만 신호가 약하고, **인기도 기반**은 인기 아이템을 음성으로 더 자주 뽑아 인기 편향을 줄이려는 방법이다.

## 쉽게 말하면
"안 산 상품"을 뽑아 오답 노트를 만들 때, 전 상품에서 제비뽑기(균등)를 하면 잘 안 팔리는 상품만 잔뜩 걸린다. 그래서 잘 팔리는데도 안 산 상품(인기도 기반)을 더 자주 뽑아 "인기 있다고 다 좋아하는 건 아니다"를 가르친다.

## 자세히
(Negative Sampling in Recommendation 설문 요약 기준)
- **균등 표집**: 구현이 쉽고 효율적이지만 정보량이 적은 음성이 많다(설문: 효율적이지만 informative한 신호 부족).
- **인기도 기반 표집**: 인기 아이템이 음성으로 뽑힐 확률이 높아 **인기 편향 완화**와 롱테일 추천에 도움이 된다고 보고된다.
- **한계**: 인기도 기반 정적 표집도 자체의 인기 편향·동조 편향을 가진다(설문). 인기 아이템은 사실 좋아할 가능성이 높아 [거짓 음성](#false-negatives-recsys) 위험도 있다(해석).
- **적응형 표집**: 모델 점수에 따라 바꾸는 방식([어려운 음성](#hard-negative-mining-implicit)).
- 결론(요약): 균등이 견고한 기준선, 인기도 표집은 편향 완화용, 어려운 음성은 거짓 음성 제어가 관건.

## 그림으로 보기
```mermaid
flowchart LR
    A["안 본 아이템 풀"] --> U["균등: 모두 같은 확률"]
    A --> P["인기도: 인기 클수록 확률↑"]
    U --> L["쉬운 음성 위주"]
    P --> M["인기 편향 완화, 거짓 음성 위험"]
```
```mermaid
flowchart TD
    S["표집 분포"] --> U2["균등"]
    S --> P2["인기도^α"]
    S --> H2["모델 기반"]
```

## 예시
```python
p = (item_pop ** 0.75); p /= p.sum()          # 인기도 기반(α=0.75 같은 완화)
neg = np.random.choice(items, size=5, p=p)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 균등 | 단순·견고, 신호 약함 |
| 인기도 기반 | 인기 편향 완화, 거짓 음성 위험 |
| [어려운 음성](#hard-negative-mining-implicit) | 모델 점수 기반 |

## 더 읽을거리
- [Negative Sampling in Recommendation: A Survey and Future Directions](https://www.alphaxiv.org/abs/2409.07237) — 정적·적응형 전략 분류.
- [Evaluating and Addressing Fairness Across User Groups in Negative Sampling (arXiv 2304.07487)](https://arxiv.org/pdf/2304.07487) — 인기도 표집과 편향 논의.
