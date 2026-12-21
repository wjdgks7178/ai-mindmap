# 배치 내 음성 표본

> 한 미니배치 안에서 **다른 사용자의 정답 항목들을 내 음성(부정 예시)으로 재활용**하는 학습 요령. 추가 샘플링·인코딩 비용이 거의 없지만 인기 항목이 음성으로 과하게 뽑히는 편향이 있다.

## 쉽게 말하면
시험 문제를 만들 때 따로 오답 보기를 만들지 않고, 같은 시험지의 다른 문제 정답을 보기로 가져다 쓰는 방식이다. 공짜라서 편하지만, 자주 출제되는(인기 있는) 정답이 보기에 너무 자주 들어가서 인기 항목이 계속 "오답"으로 학습된다.

## 자세히
- **방식**: 배치의 각 (질의, 정답 항목) 쌍에서 같은 배치의 다른 정답 항목을 음성으로 쓴다. 배치 크기 2048이면 질의마다 음성 2047개. 인배치 소프트맥스 P_B(y_i|x_i) = e^{s(x_i,y_i)} / Σ_{j∈B} e^{s(x_i,y_j)} (s는 내적). 어려운 음성에 자연히 더 큰 기울기가 간다(InfoNCE 관점).
- **편향**: 항목이 배치에 나오는 빈도는 학습 데이터 빈도에 비례한다(멱법칙). 인기 항목은 음성으로 과하게 벌점을 받고 롱테일은 거의 음성으로 안 나온다. 서빙에서 인기 항목이 억눌리고 엉뚱한 롱테일이 올라올 수 있다.
- **logQ 보정**(Yi 외 RecSys 2019): 로짓에서 log p_j(배치에서 항목 j가 뽑힐 확률)를 뺀다: s^c = s − log p_j. 보정 손실 L_B = −(1/B)Σ r_i·log P_B^c. **p_j는 스트리밍으로 추정**: 해시 슬롯별 배열 A(마지막으로 본 스텝)와 B(출현 간격의 이동 평균)를 두고 B[h(y)] ← (1−α)B[h(y)] + α(t − A[h(y)]), A[h(y)] ← t, 추정 p̂ = 1/B[h(y)]. 한 실무자의 MovieLens 재현 실험은 Recall@50이 약 14%→17%로 올랐다고 보고(블로그 사례, 일반화 금물).
- **대안·보완**(Naskov 개요 글 정리):
  - 균일 음성: 편향은 없지만 너무 쉬워 기울기가 사라져 학습이 정체.
  - **혼합 네거티브 샘플링(MNS)**: 배치 음성 + 균일 샘플 B′개. B′가 크면 정보량이 적고 작으면 편향이 남는다.
  - 하드 네거티브: 정보량은 크지만 Facebook 인물 검색에서 하드 네거티브만 쓰자 무작위 대비 재현율이 절대 55% 하락했다고 한다. 순위 101~500 구간 샘플링이 가장 어려운 것보다 낫고, 무작위 기반 + 하드 혼합이 최선이었다.
  - **거짓 음성**: 실제로는 관련 있는 항목. 하드 음성일수록 위험. Qwen3 Embedding은 배치에서 정답 점수+0.1 마진을 넘는 항목을 마스킹한다(주장 출처: 해당 글).

## 그림으로 보기
```mermaid
flowchart LR
    B["배치: (q1,i1) (q2,i2) (q3,i3)"] --> N["q1의 음성: i2, i3"]
    B --> N2["q2의 음성: i1, i3"]
```
```mermaid
flowchart TD
    L["로짓 s(x, y)"] --> C["보정: s − log p"]
    F["항목 빈도 추정<br/>해시 + 출현 간격"] --> C
    C --> S["소프트맥스 손실"]
```

## 예시
```python
logits = q @ v.T                      # (B, B) 배치 내 모든 질의-항목 점수
logits = logits - torch.log(p_item)   # logQ 보정, p_item은 (B,) 항목 샘플링 확률 추정
loss = F.cross_entropy(logits / tau, torch.arange(B))  # 대각선이 정답
```
(개념 코드. p_item 추정은 위 스트리밍 알고리즘.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 배치 내 음성 | 공짜, 인기 편향 |
| 균일 음성 | 편향 없음, 너무 쉬움 |
| 하드 음성 | 정보량 큼, 거짓 음성 위험 |
| [네거티브 샘플링(MF)](#negative-sampling-mf) | 행렬 분해에서 무작위 음성을 뽑는 고전적 버전 |

## 더 읽을거리
- [Negative Sampling for Embedding-Based Retrieval: An Overview](https://naskovai.github.io/posts/negative-sampling-ebr-overview/) — 인배치·균일·하드·거짓 음성 정리.
- [Sampling Bias Corrected Neural Modeling… 노트(Calvin Feng)](https://calvinfeng.gitbook.io/machine-learning-notebook/supervised-learning/recommender/sampling_bias_corrected_neural_modeling_for_large_corpus_item_recommendations) — 수식·Algorithm 1·2(2차 자료).
