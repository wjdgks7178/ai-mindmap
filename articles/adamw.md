# AdamW

> Adam에서 **가중치 감쇠(weight decay)를 기울기 갱신과 분리해** 적용하도록 고친 옵티마이저다. Adam에 L2 페널티를 더하는 것과 진짜 가중치 감쇠는 같지 않다는 지적에서 나왔고, 요즘 트랜스포머 학습의 기본값으로 널리 쓰인다.

## 쉽게 말하면
Adam은 "경사가 큰 곳은 보폭을 줄이는" 똑똑한 걸음걸이다. 여기에 "몸무게를 매번 조금씩 줄이는 규칙(감쇠)"을 경사 계산에 섞으면 보폭 조절과 얽혀 규칙이 흐트러진다. AdamW는 감쇠를 걸음걸이와 **따로** 적용한다.

## 자세히
(출처: Loshchilov & Hutter "Decoupled Weight Decay Regularization", arXiv:1711.05101 초록과 PyTorch 2.15 문서 `torch.optim.AdamW`를 열어 확인, 2026-12-04. 2017-11 제출, ICLR 2019.)
- **논문의 문제 제기**: **SGD에서는 L2 정규화와 가중치 감쇠가 (학습률로 조정하면) 동등**하지만, **Adam 같은 적응형 알고리즘에서는 동등하지 않다.** 많은 구현이 L2를 "weight decay"라 부르는 것이 오해를 부른다.
- **제안(논문)**: 가중치 감쇠를 손실에 대한 **기울기 기반 갱신과 분리(decoupled)** 해 원래 정식화로 되돌린다.
- **보고된 효과(논문)**: 최적 감쇠 계수가 **학습률에 의존하지 않게** 되어(SGD·Adam 모두) 튜닝이 쉬워지고, Adam의 일반화가 크게 좋아져 이미지 분류에서 모멘텀 SGD에 근접한다.
- **PyTorch 문서의 정식**: 각 반복에서 **θₜ ← θₜ₋₁ − γλθₜ₋₁**을 먼저 적용한 뒤 모멘트 추정을 갱신한다. 문서는 "가중치 감쇠가 모멘텀이나 분산 추정에 **누적되지 않는다**"고 적는다. 감쇠항이 gₜ에 포함되지 않으므로 mₜ·vₜ에 들어가지 않는다.
- **기본값(문서)**: lr 1e-3, betas (0.9, 0.999), eps 1e-8, **weight_decay 0.01**, amsgrad False. (Adam의 weight_decay 기본은 0이라는 것은 이 노드에서 직접 확인하지 않았다.)
- **쓸 때(해석)**: 정규화가 필요한 대규모 모델의 사실상 기본 선택으로 자주 쓰인다. 감쇠를 적용하지 않을 파라미터(편향·정규화 층)를 따로 분리하는 관행도 있다.

## 그림으로 보기
```mermaid
flowchart TD
  subgraph Adam_L2["Adam + L2"]
    A1["기울기 g + λθ"] --> A2["모멘트 m·v에 섞임"] --> A3["적응형 보폭에 의해 감쇠가 왜곡"]
  end
```
```mermaid
flowchart TD
  subgraph AdamW["AdamW"]
    B1["θ ← θ − γλθ 감쇠 따로"] --> B2["기울기 g로 m·v 갱신"] --> B3["θ ← θ − 적응형 갱신"]
  end
```

## 예시
```python
import torch
opt = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=0.01)
```
- 파인튜닝 설정에서 `weight_decay=0.01`과 학습률 스케줄러를 함께 쓰는 구성이 흔하다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| AdamW | 감쇠를 분리 적용 |
| Adam + L2 | 감쇠가 기울기와 섞여 적응형 보폭의 영향을 받음 |
| [SGD](#sgd-optimizer) | L2와 가중치 감쇠가 (스케일 조정 시) 동등 |
| [옵티마이저 Adam](#optimizer-adam) | AdamW의 바탕이 되는 방법 |

## 더 읽을거리
- [Decoupled Weight Decay Regularization (arXiv:1711.05101)](https://arxiv.org/abs/1711.05101) — L2와 가중치 감쇠의 차이(초록 확인).
- [torch.optim.AdamW (PyTorch 문서)](https://docs.pytorch.org/docs/2.15/generated/torch.optim.AdamW.html) — 기본값과 정식(열어 확인).
