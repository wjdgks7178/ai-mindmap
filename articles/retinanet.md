# RetinaNet

> Focal Loss의 효과를 보이려고 만든 단순한 1단계(조밀) 탐지기. 특징 피라미드(FPN)와 앵커 박스 위에서 분류·박스 회귀 두 개의 작은 서브넷을 돌린다(Lin 외, 2017).

## 쉽게 말하면
정찰병 없이 모든 칸을 직접 살피는 탐지기다. 대신 쉬운 배경 칸에 시간을 쓰지 않도록 채점 방식(Focal Loss)을 바꿔서, 느린 2단계 탐지기만큼 정확하면서 1단계의 단순함을 지킨다.

## 자세히
(Focal Loss for Dense Object Detection, arXiv 1708.02002 기준)
- **구성**: 백본 합성곱 네트워크 + **특징 피라미드**(레벨 P3~P7) 위에 두 개의 서브넷을 올린다. 하나는 합성곱으로 **객체 분류**를, 다른 하나는 박스 **회귀**를 수행한다. 레벨마다 앵커 9개(3개 비율 × 3개 크기 배수)를 쓴다([앵커 박스](#anchor-boxes)).
- **성능 주장**: ResNet-101-FPN 백본의 최고 모델이 COCO test-dev AP **39.1**을 **5 fps**로 달성해, 이전의 1단계·2단계 단일 모델 최고 결과를 앞섰다고 논문은 말한다. ResNet-50/101-FPN을 다섯 가지 입력 크기(400~800)로 돌린 변형을 그림으로 보이며 이들이 당시 모든 탐지기의 "상한 포락선"을 이룬다고 적는다(논문 그림 표의 예: RetinaNet-101-800이 AP 37.8, 198ms).
- **초기화 요령**: 이진 분류 모델의 기본 초기화는 두 클래스의 확률을 같게(0.5) 두는데, 클래스 불균형이 있으면 빈번한 클래스의 손실이 전체를 지배해 학습이 불안정하다. 그래서 희귀 클래스(전경)의 초기 확률에 **사전값 π**(예: 0.01)를 두는 초기화를 쓴다. 손실 함수가 아니라 **모델 초기화**의 변경이라고 논문이 강조한다.
- **2단계 탐지기와의 대비**: 2단계 탐지기는 ① 두 단계 캐스케이드 ② 편향된 미니배치 샘플링(예: 양성:음성 1:3)으로 불균형을 다룬다. 이는 샘플링으로 구현한 암묵적 α-균형이며, Focal Loss는 이 메커니즘을 손실 설계로 대체한다([Focal Loss](#focal-loss), [1단계 vs 2단계](#one-stage-vs-two-stage-detector)).
- 최근의 대안과 비교한 위치는 이번에 확인하지 못했다.

## 그림으로 보기
```mermaid
flowchart LR
    I["이미지"] --> B["백본 + 특징 피라미드 P3~P7"]
    B --> C["분류 서브넷: 앵커마다 K개 클래스 확률"]
    B --> R["회귀 서브넷: 앵커마다 박스 보정 4개"]
    C --> O["Focal Loss로 학습"]
```
```mermaid
flowchart TD
    A["전경 사전확률 π=0.01로 초기화"] --> S["초반 배경 손실 폭주 방지"]
    F["Focal Loss"] --> E["쉬운 예제 영향 축소"]
    S --> T["안정적인 조밀 탐지 학습"]
    E --> T
```

## 예시
```python
import torchvision
m = torchvision.models.detection.retinanet_resnet50_fpn(weights="DEFAULT")
m.eval()
# out = m([image_tensor])  # boxes, labels, scores
```
공장 비전 검사처럼 배경이 대부분인 이미지에서 불량 위치를 찾는 과제에 후보로 시험한다. 같은 데이터에서 Faster R-CNN과 mAP·속도를 직접 비교해 고른다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RetinaNet | 1단계, 앵커 기반, Focal Loss |
| Faster R-CNN | 2단계, RPN 제안 후 정밀 보정 |
| [YOLO 계열](#yolo-family) | 1단계, 격자 기반 한 번 예측 |
| [DETR](#detr-transformer-detector) | 앵커·NMS 없는 집합 예측 |

## 더 읽을거리
- [Focal Loss for Dense Object Detection (arXiv 1708.02002)](https://arxiv.org/abs/1708.02002) — RetinaNet 구조와 성능.
