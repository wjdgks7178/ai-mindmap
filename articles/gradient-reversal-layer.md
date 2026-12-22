# 그래디언트 반전 층

> 순전파에서는 값을 그대로 통과시키고 **역전파에서는 기울기의 부호를 뒤집는** 층. 앞쪽 특징이 보조 분류기가 맞히기 어려운 쪽(예: 도메인·민감 속성을 지우는 쪽)으로 학습되게 만든다.

## 쉽게 말하면
선생님(주 과제)은 "더 잘 알려 줘"라고 하고, 감시자(보조 분류기)는 "네 표현에서 성별이 보인다"고 지적한다. 반전 층은 감시자의 지적을 반대 방향으로 전달해, 표현이 성별을 숨기도록 학습시킨다.

## 자세히
(Ganin & Lempitsky, "Unsupervised Domain Adaptation by Backpropagation", arXiv 1409.7495 초록 기준)
- **원 용도**: 라벨 있는 원천 도메인에서 라벨 없는 목표 도메인으로 적응. 학습이 **주 과제에 유용하면서 도메인 이동에 불변한 특징**을 선호하도록 한다.
- **구현**: 기존 순방향 구조에 표준 층 몇 개와 **그래디언트 반전 층**을 더해 **일반 역전파**로 학습할 수 있다. Office 데이터셋에서 이전 최신 성능을 앞섰다고 보고.
- **추천 프라이버시·공정성으로의 응용(해석)**: 보조 분류기가 사용자 임베딩에서 **민감 속성**을 맞히려 하고, 반전 층이 임베딩을 그 속성 정보가 사라지게 학습시킨다. 속성 추론 공격([속성 추론 공격](#attribute-inference-attack))에 대한 방어로 쓴다.
- **한계(해석)**: 완벽히 지워지지 않을 수 있고 대리 변수로 새기도 한다([대리 변수 누수](#proxy-variable-leakage)). 정확도 손실이 따른다([공정성-정확도 트레이드오프](#fairness-accuracy-tradeoff-recsys)).

## 그림으로 보기
```mermaid
flowchart LR
    X["입력"] --> F["특징 추출기"] --> T["주 과제 헤드"]
    F --> G["그래디언트 반전 층 (역전파 부호 반전)"] --> A["민감 속성 분류기"]
```
```mermaid
flowchart TD
    A["속성 분류기: 맞히려 학습"] --> B["반전 층: 특징은 틀리게 학습"] --> C["속성 정보 제거"]
```

## 예시
```python
class GradReverse(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x, lam): ctx.lam = lam; return x.view_as(x)
    @staticmethod
    def backward(ctx, g): return -ctx.lam * g, None
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 그래디언트 반전 | 적대적 특징 학습 |
| 난독화(BlurMe) | 데이터 변형 |
| 차등 프라이버시 | 노이즈 보장 |

## 더 읽을거리
- [Unsupervised Domain Adaptation by Backpropagation (arXiv 1409.7495)](https://arxiv.org/abs/1409.7495) — 그래디언트 반전 층.
