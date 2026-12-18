# 가중치 감쇠

> 학습할 때마다 **가중치를 아주 조금씩 0 쪽으로 줄여서** 가중치가 커지는 것을 억제하는 정규화 기법. 가중치가 작을수록 모델이 단순하고 매끄러워져 **과적합**이 줄어든다. 전통적인 SGD에서는 L2 벌점과 같지만, **Adam 계열에서는 둘이 다르다**는 점이 핵심이다.

## 쉽게 말하면
**풍선에서 바람을 조금씩 빼는** 것과 같다. 학습은 풍선을 계속 부풀리려(가중치를 키우려) 하는데, 매 걸음마다 일정 비율로 바람을 빼 주면 풍선이 터질 정도로 커지는 것(특정 가중치가 지나치게 커져 훈련 데이터에 과하게 맞춤)을 막는다.

## 자세히
(Loshchilov & Hutter, *Decoupled Weight Decay Regularization*, arXiv 1711.05101, 초록 직접 읽음 / PyTorch AdamW 문서 직접 읽음)
- **기본 개념**: 갱신마다 `θ ← θ − γλθ`(γ=학습률, λ=감쇠 계수)로 가중치를 비율 `γλ`만큼 줄인다.
- **L2 정규화와의 관계**: 손실에 `(λ/2)‖θ‖²`를 더하는 L2 벌점은 **표준 SGD에서는 가중치 감쇠와 동치**다([L2 정규화](#l2-regularization)). 그러나 **Adam 같은 적응형 최적화기에서는 동치가 아니다** — L2 항의 기울기가 적응형 스케일링을 거치기 때문이다. 많은 구현이 L2를 "weight decay"라 불러 혼동을 낳는다.
- **분리된 감쇠(AdamW)**: 논문은 감쇠를 기울기 기반 갱신에서 **분리**(decouple)하자고 제안해 AdamW가 나왔다. 주장된 이점: 최적 감쇠값이 **학습률과 거의 독립**이 되고, Adam의 **일반화가 크게 개선**되어 이미지 분류에서 모멘텀 SGD와 경쟁할 만해진다. TensorFlow·PyTorch에 구현됐다.
- **PyTorch `AdamW` 기본값**: `lr=1e-3`, `betas=(0.9, 0.999)`, `eps=1e-8`, **`weight_decay=0.01`**. 알고리즘은 매 반복 처음에 감쇠 `θ ← θ − γλθ`를 적용하며, 감쇠가 **모멘텀·분산 추정에 누적되지 않는다**고 문서는 설명한다. 반면 `torch.optim.Adam(weight_decay=…)`는 L2 방식(기울기에 더함)이다([AdamW](#adamw)).
- **실무 팁(해석)**: 편향(bias)·정규화 층의 가중치에는 감쇠를 적용하지 않는 관행이 흔하다(파라미터 그룹으로 분리). 감쇠 값은 학습률·배치 크기와 함께 튜닝한다([하이퍼파라미터 튜닝](#hyperparameter-tuning)).

## 그림으로 보기
```mermaid
flowchart LR
    W["가중치 θ"] --> D["감쇠: θ − γλθ"]
    G["기울기 갱신"] --> U["최종 갱신"]
    D --> U
    U --> W2["새 가중치"]
```
```mermaid
flowchart TD
    L2["L2 벌점<br/>기울기에 λθ를 더함"] --> S1["SGD: 감쇠와 동치"]
    L2 --> S2["Adam: 적응형 스케일을 거쳐 동치 아님"]
    DC["분리된 감쇠 AdamW"] --> S3["감쇠를 갱신과 분리 → 일반화 개선"]
```

## 예시
```python
import torch
opt = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=0.01)
# 편향·LayerNorm 은 감쇠 제외(관행)
decay = [p for n, p in model.named_parameters() if p.ndim >= 2]
no_decay = [p for n, p in model.named_parameters() if p.ndim < 2]
opt = torch.optim.AdamW([{"params": decay, "weight_decay": 0.01},
                         {"params": no_decay, "weight_decay": 0.0}], lr=1e-3)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [L2 정규화](#l2-regularization) | 손실에 벌점 추가. SGD에선 감쇠와 동치, Adam에선 아님 |
| [AdamW](#adamw) | 분리된 가중치 감쇠를 쓰는 Adam 변형 |
| [L1 정규화](#l1-regularization) | 가중치를 0으로 만들어 희소하게 함. 감쇠는 작게 줄임 |
| [과적합](#overfitting) | 감쇠가 막으려는 문제 |

## 더 읽을거리
- [Decoupled Weight Decay Regularization (arXiv 1711.05101)](https://arxiv.org/abs/1711.05101) — L2와 감쇠의 차이, AdamW(초록 직접 읽음).
- [PyTorch AdamW 문서](https://docs.pytorch.org/docs/2.16/generated/torch.optim.AdamW.html) — 기본값과 감쇠 갱신식(직접 읽음).
