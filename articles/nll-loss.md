# NLLLoss와 log-softmax

> **NLLLoss**는 "정답 클래스에 준 **로그 확률**의 음수"를 손실로 쓴다. 입력이 이미 로그 확률이어야 하므로 앞에 **LogSoftmax**를 붙이고, 둘을 합친 것이 `CrossEntropyLoss`다.

## 쉽게 말하면
시험에서 정답 칸에 걸어 둔 확률이 높을수록 점수가 좋고 낮을수록 벌점이 커지는 방식이다. 확률 0.9에 걸었으면 벌점이 작고 0.1에 걸었으면 크다. 곱셈 대신 로그를 쓰면 계산이 안정적이다.

## 자세히
(PyTorch `NLLLoss` 문서 2.15, 2026-12-16 확인.)
- 입력: **로그 확률**(N×C 또는 N×C×d₁…). 문서는 네트워크 끝에 `LogSoftmax` 층을 붙여 만들라고 한다. 타깃은 클래스 인덱스 [0, C−1].
- 식: 샘플별 손실 lₙ = −w_{yₙ} · xₙ,yₙ — 정답 클래스의 로그 확률에 음수를 취하고 클래스 가중치를 곱한다.
- **CrossEntropyLoss와의 관계**: CrossEntropyLoss는 LogSoftmax와 NLLLoss를 함께 수행하므로 **로짓(원 출력)에 바로** 쓸 수 있다("추가 층을 원치 않으면 CrossEntropyLoss를 쓰라").
- 옵션: `reduction`('mean' 기본, 'sum', 'none'), 불균형 데이터용 클래스별 `weight`, `ignore_index`(기본 −100; 해당 타깃은 손실·기울기에서 제외 — LLM 학습에서 패딩·프롬프트 토큰을 제외하는 데 쓰는 관행).
- 왜 로그 확률인가(일반 설명): softmax 확률을 곱·로그로 따로 계산하면 언더플로가 나기 쉬워 [log-sum-exp](#logsumexp-cross-entropy-fused) 방식으로 한 번에 계산한다.

## 그림으로 보기
```mermaid
flowchart LR
  Z["로짓"] --> L["LogSoftmax"] --> N["NLLLoss<br/>−정답 로그 확률"]
  Z --> C["CrossEntropyLoss<br/>(위 둘을 합친 것)"]
```

## 예시
```python
import torch.nn as nn
logp = nn.LogSoftmax(dim=1)(logits)
loss = nn.NLLLoss()(logp, target)
loss2 = nn.CrossEntropyLoss()(logits, target)   # 같은 값
```

## 헷갈리는 것과 비교
| 손실 | 입력 |
|---|---|
| NLLLoss | 로그 확률 |
| CrossEntropyLoss | 로짓 |
| BCELoss | 이진 확률 |

## 더 읽을거리
- [PyTorch NLLLoss](https://docs.pytorch.org/docs/2.15/generated/torch.nn.NLLLoss.html) — 입력 형식과 CrossEntropyLoss 관계.
