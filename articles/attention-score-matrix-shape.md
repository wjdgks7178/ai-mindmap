# 어텐션 점수 행렬의 크기

> 어텐션에서 Q·Kᵀ는 **(질의 수 × 키 수)** 크기의 행렬이다. 자기어텐션이면 (토큰 수 × 토큰 수)라서 입력 길이가 두 배가 되면 이 행렬은 네 배가 된다.

## 쉽게 말하면
반 학생 전원이 서로를 얼마나 아는지 표로 적는다고 하자. 30명이면 30×30칸이다. 학생이 60명이 되면 사람은 두 배인데 칸은 네 배(3,600칸)다. 어텐션 점수표가 이와 같다.

## 자세히
(d2l.ai 어텐션 스코어링 함수 장 기준)
- **모양**: Q는 n×d(질의 n개), K는 m×d(키 m개), V는 m×d_v. 점수 QKᵀ는 **n×m** — 질의·키 쌍마다 점수 하나를 *행렬곱 한 번*에 계산한다. 배치·헤드 축은 앞에 붙고 곱은 마지막 두 축에서 일어난다. 이는 [행렬 모양 호환](#matrix-shape-compatibility)(안쪽 d가 같아야 함)의 직접 적용이다.
- **스케일링**: q·k의 원소가 평균 0, 분산 1로 독립이면 내적의 분산은 d. √d로 나누면 분산이 1로 돌아와 softmax가 포화하지 않는다. 직접 실험(d=64): 원점수 분산 약 53, √d로 나눈 뒤 약 0.83(표본이 작아 오차 있음).
- **softmax**: 점수 행렬의 각 *행*을 키 방향으로 정규화해 질의별 가중치 합이 1. 출력은 weights·V로 n×d_v.
- **마스크**: 허용된 쌍만 True인 불리언 마스크, 막힌 쌍은 점수를 dtype의 가장 작은 유한 값으로 바꿔 softmax 후 가중치 0(NaN 없이). 패딩 마스크와 인과 마스크는 논리 AND로 결합한다. 마스크 (n×m)은 [브로드캐스팅](#broadcasting)으로 배치·헤드에 확장된다.
- **메모리**(직접 계산, 헤드 하나, fp16): 토큰 1,024개면 약 2MB, 8,192개면 약 134MB, 128,000개면 점수 행렬 하나가 약 32.8GB. 그래서 긴 컨텍스트에는 점수 행렬을 통째로 만들지 않는 FlashAttention류가 필요하다(일반 지식). 학습 메모리 관점은 [GPU 메모리 구성](#gpu-memory-budget-training).
- 트랜스포머 논문(Vaswani 외 2017)의 요지는 순환·합성곱 없이 어텐션만으로 구성해 더 빠르게 학습한다는 것이다(초록).

## 그림으로 보기
```mermaid
flowchart LR
    Q["Q: n×d"] --> M["Q·Kᵀ"]
    K["Kᵀ: d×m"] --> M
    M --> S["점수 n×m"]
    S --> SM["softmax(행 방향)"]
    SM --> O["·V → n×d_v"]
```

```mermaid
flowchart TD
    T1["토큰 1k → 1M칸"] --> T2["토큰 8k → 67M칸"] --> T3["토큰 128k → 16G칸"]
```

## 예시
```python
import numpy as np
Q = np.random.randn(5, 64); K = np.random.randn(7, 64); V = np.random.randn(7, 16)
S = Q @ K.T / np.sqrt(64)      # (5, 7)
W = np.exp(S - S.max(1, keepdims=True)); W /= W.sum(1, keepdims=True)
out = W @ V                    # (5, 16)
```
- 교육 포인트: "문서가 길어지면 AI가 갑자기 비싸지는 이유"를 칸 수의 제곱 증가로 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 자기어텐션 | Q, K가 같은 시퀀스: 점수 T×T |
| 교차어텐션 | Q는 한쪽, K는 다른 쪽: n×m |
| KV 캐시 | 추론에서 K·V를 저장(점수 행렬과 별개) |
| [행렬곱 순서](#matrix-chain-multiplication-cost) | 어텐션은 (QKᵀ)V의 순서가 비용을 좌우 |

## 더 읽을거리
- [Dive into Deep Learning: Attention Scoring Functions](https://d2l.ai/chapter_attention-mechanisms-and-transformers/attention-scoring-functions.html) — Q·K·V 모양, √d 스케일링, 마스킹.
- [Attention Is All You Need (arXiv 1706.03762)](https://arxiv.org/abs/1706.03762) — 초록만 확인.
