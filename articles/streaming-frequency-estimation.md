# 스트리밍 빈도 추정

> 데이터가 계속 흘러들어올 때, 항목별 등장 확률을 **"이 항목이 마지막으로 나온 뒤 몇 스텝 만에 다시 나왔나"의 이동 평균**으로 어림해 두는 방법. logQ 보정에 필요한 Q를 따로 전체 집계 없이 구한다.

## 쉽게 말하면
버스 정류장에서 "버스가 5분마다 온다"는 걸 알면 하루 운행 횟수를 안다. 전체 운행표를 외우지 않고도 "지난번 이후 몇 분 걸렸나"를 계속 평균 내면 된다. 자주 나오는 항목은 간격이 짧고, 드문 항목은 길다. 간격의 역수가 곧 등장 빈도다.

## 자세히
(Yi 외 RecSys 2019의 Algorithm 2를 정리한 Calvin Feng 노트 기준)
- **입력**: 학습률 α, 크기 H인 배열 A·B, 항목을 H개 칸 중 하나에 대응시키는 해시 함수 h.
- **갱신**(스텝 t마다, 배치에 나온 각 항목 y): B[h(y)] ← (1−α)·B[h(y)] + α·(t − A[h(y)]), 그다음 A[h(y)] ← t. A는 칸이 마지막으로 나온 스텝, B는 출현 간격의 이동 평균.
- **추정**: p̂(y) = 1 / B[h(y)]. 이 값을 logQ 보정의 p_j로 쓴다([logQ 보정](#logq-correction)).
- **장점**: 항목 전체를 세는 사전이 필요 없고 메모리가 H로 고정. 분포가 변해도 이동 평균이 따라간다(α가 클수록 빠르게 반응).
- **직접 돌려 본 시뮬레이션**(항목 50개, 확률 ∝ 1/순위, 스텝 10만 번, α=0.01, H=1000): 진짜 p vs 추정 — 1위 0.2223 vs 0.2308, 2위 0.1111 vs 0.1059, 10위 0.0222 vs 0.0209, 50위 0.0044 vs 0.0044. 5% 안팎 오차로 따라간다. 간단한 설명용 실험이다.
- **한계(해석)**: 해시 충돌이 있으면 서로 다른 항목이 같은 칸을 공유해 추정이 섞인다. 스텝 단위라 배치 크기를 바꾸면 의미가 바뀐다(확률은 "배치에서 뽑힐 확률"로 정의).

## 그림으로 보기
```mermaid
flowchart TD
    Y["배치의 항목 y"] --> H["해시 칸 h(y)"]
    H --> G["간격 = t − A[h]"]
    G --> U["B ← (1−α)B + α·간격"]
    U --> A2["A ← t"]
    U --> P["p̂ = 1 / B"]
```
```mermaid
flowchart LR
    I1["자주 나옴<br/>간격 짧음"] --> P1["p̂ 큼"]
    I2["드물게 나옴<br/>간격 김"] --> P2["p̂ 작음"]
```

## 예시
```python
for t, batch in enumerate(stream, 1):
    for y in batch:
        h = hash(y) % H
        B[h] = (1 - alpha) * B[h] + alpha * (t - A[h])
        A[h] = t
p_hat = 1.0 / B[hash(item) % H]
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스트리밍 간격 추정 | 흐름에서 온라인으로, 고정 메모리 |
| 전체 빈도 집계 | 정확하지만 별도 집계·저장 필요 |
| Count-Min Sketch | 횟수를 근사하는 다른 스케치(이 글 범위 밖) |

## 더 읽을거리
- [Sampling Bias Corrected Neural Modeling… 노트(Calvin Feng)](https://calvinfeng.gitbook.io/machine-learning-notebook/supervised-learning/recommender/sampling_bias_corrected_neural_modeling_for_large_corpus_item_recommendations) — Algorithm 1·2 정리(2차 자료).
- [Two-Tower Models — Recommendation Systems At Scale](https://www.machinelearningatscale.com/recommendation-systems-at-scale/two-tower-models/) — logQ가 쓰이는 전체 흐름.
