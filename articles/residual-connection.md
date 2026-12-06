# 잔차 연결

> 블록의 출력을 F(x)가 아니라 **F(x) + x**로 만드는 구조. 입력 x를 건너뛰어 더해 주므로 각 블록은 "입력에서 얼마나 고칠지(잔차)"만 학습한다.

## 쉽게 말하면
원고를 처음부터 다시 쓰는 대신 원본을 그대로 두고 빨간 펜으로 고친 부분만 적는 것이다. 고칠 게 없으면 빨간 펜을 안 쓰면 되고(항등), 고칠 게 있으면 그 부분만 쓴다. 학습이 훨씬 쉬워진다.

## 자세히
- **블록**(위키피디아): 출력 F(x)+x. F는 하위 망, x는 블록 입력이며 skip connection이 x를 F 너머로 운반해 더한다. 차원이 다르면 투영 P(x)(보통 학습된 선형 사상)로 바꾼다.
- **효과**: 항등이 기본값이 되어 [퇴화 문제](#degradation-problem)를 풀었다. 입력이 변하지 않고 통과해 얕은 층의 기울기에 깊은 층에서 오는 직접 항이 들어가 기울기 소실을 일부 완화한다(다만 소실만이 원인은 아니라고 출처가 밝힘).
- **병목 블록**: 1×1 합성곱으로 차원을 줄이고 3×3으로 처리한 뒤 1×1로 복원. ResNet-50·101·152가 사용.
- **사전 활성화(pre-activation)**: 활성·정규화를 잔차 함수 앞에 두어 skip 경로를 순수 항등으로 유지. 200~1,000층 이상 모델을 학습했다고 서술.
- **트랜스포머**: 모든 트랜스포머에 잔차 연결이 있고 매우 깊은 트랜스포머는 이것 없이 학습이 어렵다. GPT-2 이후 블록은 대체로 pre-normalization을 쓴다.
- **역사**: Highway networks(2015)는 LSTM식 게이트를 순방향 망에 적용(ResNet은 게이트가 열린 highway와 같다). ResNet은 Kaiming He 등이 2015년 개발해 그해 ILSVRC에서 우승, CVPR 2016에 게재. 논문 초록: 152층, ImageNet 3.57% 오류(앙상블).

## 그림으로 보기
```mermaid
flowchart LR
    X["입력 x"] --> F["F: 합성곱 등"]
    X --> ADD(("+"))
    F --> ADD
    ADD --> Y["출력 F(x)+x"]
```

```mermaid
flowchart TD
    A["블록 1"] --> B["블록 2"] --> C["블록 3"]
    A -.->|"skip"| B
    B -.->|"skip"| C
```

## 예시
```python
class Block(nn.Module):
    def forward(self, x):
        return x + self.f(x)   # 잔차 연결
```
- 트랜스포머 한 층: `x = x + attention(norm(x))`, `x = x + mlp(norm(x))`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 잔차 연결 | 입력을 더해 출력(덧셈) |
| [스킵 연결](#skip-connection) | 건너뛰는 경로 일반. 덧셈형(ResNet)·이어붙임형(DenseNet) |
| Highway | 게이트로 섞는 비율 학습 |

## 더 읽을거리
- [Residual neural network (Wikipedia)](https://en.wikipedia.org/wiki/Residual_neural_network) — 블록, 병목, 사전 활성화, 역사.
- [Deep Residual Learning (arXiv 1512.03385)](https://arxiv.org/abs/1512.03385) — 원 논문 초록.
