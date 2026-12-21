# logQ 보정

> 인배치 소프트맥스의 로짓에서 **그 항목이 배치에 뽑힐 확률 Q의 로그**를 빼서, 인기 항목이 음성으로 과하게 벌점 받는 편향을 바로잡는 방법(중요도 샘플링의 응용).

## 쉽게 말하면
추첨함에 인기 상품의 응모권이 100장, 비인기 상품이 1장 들어 있다. 뽑힌 걸 그대로 "오답 보기"로 쓰면 인기 상품만 계속 오답으로 나온다. 그래서 "많이 들어 있는 만큼 한 장의 무게를 줄이고, 적게 들어 있는 건 한 장의 무게를 키워" 공평하게 센다. 로짓에서 log Q를 빼는 일이 이 무게 조정이다.

## 자세히
- **식**(Yi 외 RecSys 2019, Calvin Feng 노트 기준): 보정 로짓 s^c(x, y_j) = s(x, y_j) − log p_j. p_j는 무작위 배치에서 항목 j가 뽑힐 확률. 보정된 확률은 같은 소프트맥스에 s^c를 넣은 것이고, 손실은 L_B = −(1/B)Σ r_i·log P_B^c (r_i는 보상 가중).
- **왜 빼나**: 항목 j가 음성으로 등장할 확률이 p_j에 비례하니 분포 보정을 위해 1/p_j 중요도 가중이 필요하고, 이는 로그 공간에서 −log p_j다. 인기(p 큼)일수록 −log p가 작아 음성으로서의 영향이 줄고, 드문 항목은 커진다.
- **직접 계산해 본 장난감 예**(raw 점수가 모두 2.0, 인기 p = 0.7, 0.2, 0.1): 보정 전 음성 비중 0.333씩 → 보정 후 0.087, 0.304, 0.609. 즉 인기 항목이 음성 질량에서 차지하는 몫이 확 줄고 드문 항목의 몫이 커진다. 숫자는 설명용 가상값이다.
- **p의 추정**: 고정된 전체 빈도표 대신 스트리밍 해시 추정을 쓴다([스트리밍 빈도 추정](#streaming-frequency-estimation)). 항목 분포가 시간에 따라 변해도 추적한다.
- **주의**: 보정은 **학습할 때만** 적용하고 서빙에서는 보정 전 원래 점수(내적)로 검색한다는 설명이 일반적이다(2차 자료 기준). 한 재현 실험에서 Recall@50이 약 14%→17%로 올랐다는 블로그 보고가 있으나 일반화는 금물. 추정 Q가 틀리면 오히려 편향이 생긴다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    S["원래 로짓 s"] --> M["빼기"]
    Q["log Q<br/>항목 등장 확률"] --> M
    M --> C["보정 로짓 s^c"] --> SM["소프트맥스"]
```
```mermaid
flowchart TD
    H["인기 항목<br/>Q 큼"] --> H2["보정 후 음성 영향 작음"]
    T["드문 항목<br/>Q 작음"] --> T2["보정 후 음성 영향 큼"]
```

## 예시
```python
# logits: (B, B), q = 질의 벡터, v = 항목 벡터
logits = q @ v.T / tau
logits = logits - torch.log(item_prob)[None, :]    # 열(음성 항목)마다 log Q를 뺌
loss = F.cross_entropy(logits, torch.arange(B))
```
(개념 코드. item_prob는 스트리밍 추정 p̂.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| logQ 보정 | 음성 분포의 편향을 수식으로 보정 |
| 혼합 네거티브 샘플링 | 균일 샘플을 섞어 편향을 희석 |
| [배치 내 음성 표본](#in-batch-negatives-sampling) | 보정이 필요한 이유가 되는 샘플링 방식 |
| [인기 편향과 커버리지](#popularity-bias-coverage) | 학습이 아닌 추천 결과의 쏠림 |

## 더 읽을거리
- [Sampling Bias Corrected Neural Modeling… 노트(Calvin Feng)](https://calvinfeng.gitbook.io/machine-learning-notebook/supervised-learning/recommender/sampling_bias_corrected_neural_modeling_for_large_corpus_item_recommendations) — 수식과 알고리즘.
- [Negative Sampling for Embedding-Based Retrieval: An Overview](https://naskovai.github.io/posts/negative-sampling-ebr-overview/) — 보정·혼합·하드 음성 비교.
