# ResNet과 잔차 학습

> 층이 "출력 전체"가 아니라 "입력에 더할 차이(잔차)"만 학습하도록 지름길(skip connection)을 둔 구조로, 매우 깊은 CNN을 안정적으로 학습하게 했다.

## 쉽게 말하면
원고를 고칠 때 처음부터 새로 쓰는 것보다 "원본 + 수정 표시"로 작업하는 편이 쉽다. 고칠 게 없으면 수정 표시를 비워 두면 그만이다. ResNet의 층도 입력을 그대로 통과시키는 길을 열어 두고, 필요한 만큼의 변화만 더한다.

## 자세히
- **출처**: He, Zhang, Ren, Sun, "Deep Residual Learning for Image Recognition"(arXiv 1512.03385, 2015).
- **핵심 아이디어**: 층들이 원하는 함수 H(x)를 직접 배우는 대신 잔차 F(x)=H(x)−x를 배우고 출력은 F(x)+x. 논문은 이런 잔차 네트워크가 최적화하기 쉽고 깊이를 늘릴수록 정확도가 오른다고 보고한다.
- **깊이와 성능**: ImageNet에서 최대 152층(VGG보다 약 8배 깊지만 복잡도는 낮음). 앙상블이 ImageNet 테스트 오류율 3.57%로 ILSVRC 2015 분류 1위. 극단적으로 깊은 표현 덕에 COCO 객체 탐지에서 28% 상대 개선을 보고했고, 같은 해 ImageNet 탐지·위치 추정, COCO 탐지·분할 대회도 1위였다고 한다.
- **구조 특징**(CS231n): skip connection, 배치 정규화를 적극 사용, 끝에 완전연결층이 없음. 2016년 5월 기준 CNN의 기본 선택으로 소개됐다.
- **오늘날**: ResNet은 분류 백본, [전이학습](#transfer-learning-vision)의 시작점, 탐지기의 특징 추출기로 널리 쓰인다. skip connection 아이디어는 Transformer 블록에도 쓰인다(알려진 사실).

## 그림으로 보기
```mermaid
flowchart LR
    X["입력 x"] --> C1["합성곱 층들 F(x)"]
    X -->|"지름길 (skip)"| P["더하기"]
    C1 --> P
    P --> Y["출력 F(x) + x"]
```
```mermaid
flowchart TD
    A["일반 깊은 망: 층을 쌓을수록 학습이 어려움"] --> B["잔차 블록 도입"]
    B --> C["152층까지 정확도 향상 (ILSVRC 2015 1위)"]
```

## 예시
```python
import torchvision
m = torchvision.models.resnet50(weights="IMAGENET1K_V1")  # 사전학습 백본
```
제품 사진 분류기를 만들 때 ResNet을 백본으로 불러 마지막 층만 바꾸는 것이 가장 흔한 시작이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ResNet | 잔차 블록으로 깊이를 키움 |
| VGG | 단순히 3x3 합성곱을 깊게 쌓음 |
| [이미지 분류](#image-classification) | ResNet이 푸는 대표 과제 |
| [객체 탐지](#object-detection) | ResNet을 백본으로 쓰는 응용 |

## 더 읽을거리
- [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385) — 원 논문 초록.
- [CS231n ConvNets 노트](https://cs231n.github.io/convolutional-networks/) — 사례 연구 중 ResNet 소개.
