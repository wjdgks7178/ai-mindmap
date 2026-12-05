# ResNet

> 층 사이에 "입력을 건너뛰어 더하는" 잔차(스킵) 연결을 넣어 100층이 넘는 신경망도 학습 가능하게 한 2015년 구조.

## 쉽게 말하면
복사본 원고를 매번 처음부터 다시 쓰지 않고, "원본에서 고칠 부분만" 적어 넣는 방식이다. 고칠 것이 없으면 그냥 원본이 통과하니 층을 깊게 쌓아도 최악의 경우 얕은 모델과 비슷하게 된다.

## 자세히
- **저자**: Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun. 논문 「Deep Residual Learning for Image Recognition」(CVPR 2016). 2015년 ILSVRC 우승([ImageNet](#imagenet)).
- **핵심 식**: x ↦ F(x) + x. F는 임의의 신경망 모듈, 입력 x를 항등 스킵 연결로 다시 더한다. 층은 전체 매핑이 아니라 입력 대비 잔차를 배운다. 차원이 다르면 투영을 쓴다.
- **깊이**: 원 논문은 최대 152층(ResNet-152). 2015년 오류율 3.57%.
- **퇴화 문제**: 평범한 층을 많이 쌓으면 깊을수록 학습 정확도가 급락한다. 항등 매핑이 기본으로 있으니 잔차망은 얕은 모델을 더 쉽게 따라간다. 이 문서는 퇴화의 근본 원인이 [기울기 소실](#vanishing-gradient)만은 아니라고 지적한다.
- **트랜스포머로의 영향**: BERT·GPT 같은 모델에서 잔차 연결은 표준이며 "아주 깊은 트랜스포머는 이것 없이는 학습할 수 없다". GPT-2부터 대부분 사전 정규화 구조를 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    X["입력 x"] --> F["층들 F(x)"] --> P["+"]
    X -->|스킵 연결| P
    P --> Y["출력 F(x)+x"]
```

```mermaid
flowchart LR
    A["AlexNet 8층 2012"] --> B["ResNet 152층 2015"] --> C["트랜스포머 잔차 연결"]
```

## 예시
- 교육: "잔차 = 고칠 부분만 쓰기" 비유로 수정 이력(diff) 개념과 연결.
- 이해: 트랜스포머 블록 그림에서 "+" 화살표가 잔차 연결임을 찾아보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ResNet | 잔차 연결을 쓴 CNN |
| [CNN](#cnn-basics) | 합성곱 구조 일반 |
| [배치 정규화](#batch-normalization) | 잔차망과 함께 쓰이는 학습 안정화 기법 |

## 더 읽을거리
- [Residual neural network (Wikipedia)](https://en.wikipedia.org/wiki/Residual_neural_network) — 구조·퇴화 문제·트랜스포머 영향.
