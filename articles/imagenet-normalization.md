# ImageNet 정규화

> ImageNet으로 사전학습된 이미지 모델에 넣는 이미지는 **채널별 평균 (0.485, 0.456, 0.406), 표준편차 (0.229, 0.224, 0.225)**로 정규화해야 한다는 관행. 모델이 학습 때 본 입력 분포와 같은 모양으로 맞추는 것이다.

## 쉽게 말하면
저울이 0점 보정된 기준(학습 때의 입력)에 맞춰 만들어졌다면, 측정할 물건도 같은 조건으로 올려야 정확하다. 모델에게 "학습 때와 다른 눈금"의 이미지를 주면 엉뚱한 결과가 나온다.

## 자세히
(PyTorch 전이학습 튜토리얼과 torchvision 모델 문서를 2026-12-14에 읽었다.)
- **튜토리얼의 값**: ImageNet 정규화에 `mean = [0.485, 0.456, 0.406]`, `std = [0.229, 0.224, 0.225]`(RGB 채널 순)를 쓴다. 이 값은 ImageNet 학습 이미지의 채널별 통계로 알려져 있다(통계의 출처는 이 지도가 따로 확인하지 못했다).
- **계산**: 먼저 픽셀을 [0, 1]로 바꾼 뒤 채널마다 `(x − mean) / std`를 한다. torchvision의 `transforms.Normalize(mean, std)`가 이를 한다.
- **모델마다 전처리가 다를 수 있다(torchvision 문서)**: 문서는 "전처리에 표준 방식은 없고 모델이 어떻게 학습됐는지에 달려 있다"고 하며, 각 사전학습 가중치에 전처리가 묶여 있으니 `weights.transforms()`를 쓰라고 안내한다. 예: `weights = ResNet50_Weights.DEFAULT; preprocess = weights.transforms()`. 가중치마다의 추론 변환은 해당 가중치 문서에 적혀 있다.
- **평가 모드**: 추론 전에 `model.eval()`을 호출해 배치 정규화 등이 올바르게 동작하게 한다(문서).
- **실수의 결과(해석)**: 정규화를 빼먹거나 다른 값을 쓰면 정확도가 눈에 띄게 떨어질 수 있다. 에러가 나지 않아 발견이 어렵다. 파인튜닝 때도 같은 전처리를 쓴다(튜토리얼도 훈련·검증에 같은 정규화를 적용).
- **새 데이터에서**: 사전학습 모델을 쓸 때는 **내 데이터의 평균·표준편차가 아니라 사전학습 때의 값**을 쓴다. 처음부터 학습하는 모델은 내 데이터 통계를 쓰는 것이 자연스럽다.

## 그림으로 보기
```mermaid
flowchart LR
  P["원본 픽셀 0~255"] --> S["0~1로 스케일"] --> N["채널별 (x−mean)/std"] --> M["사전학습 모델"]
```
```mermaid
flowchart TD
  W["사전학습 가중치 선택"] --> T["weights.transforms()"]
  T --> R["리사이즈·크롭·정규화 한 번에"]
```

## 예시
```python
from torchvision.models import ResNet50_Weights
w = ResNet50_Weights.DEFAULT
preprocess = w.transforms()
x = preprocess(img).unsqueeze(0)
```
- 교육 소재: "같은 사진도 전처리가 다르면 다른 입력"이라는 점을 두 가지 전처리로 예측을 비교해 체험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정규화(이미지) | 채널별 평균·표준편차로 맞춤 |
| [배치 정규화](#batch-normalization) | 네트워크 내부 층의 정규화 |
| 스케일링(0~1) | 픽셀값 범위만 줄임 |
| [전이학습](#transfer-learning) | 사전학습 전처리를 따라야 하는 맥락 |

## 더 읽을거리
- [Transfer Learning Tutorial (PyTorch)](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html) — mean·std 값(직접 읽음).
- [Models and pre-trained weights (torchvision)](https://docs.pytorch.org/vision/stable/models.html) — weights.transforms()(직접 읽음).
