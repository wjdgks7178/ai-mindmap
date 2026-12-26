# ResNet 깊이 변형

> ResNet은 층 수에 따라 resnet18·34·50·101·152 같은 여러 크기가 있다. 숫자가 클수록 정확도는 오르지만 파라미터·계산량이 늘고, **고르는 기준은 "데이터 양·속도 요구·메모리"**다.

## 쉽게 말하면
같은 자동차 모델에도 경차·세단·SUV가 있다. 시내 배달엔 경차(resnet18)가 빠르고 싸며, 장거리 짐 운반엔 큰 차(resnet152)가 낫지만 기름을 더 먹는다. 대부분의 일상 업무엔 가운데 급(resnet50)이 가장 무난하다.

## 자세히
- **torchvision 모델 표**(공식 models 문서, 2026-12 직접 읽음. ImageNet-1k 검증 정확도 Acc@1 / 파라미터 / GFLOPS):
  - resnet18 (V1 가중치): 69.76% / 11.7M / 1.81
  - resnet34 (V1): 73.31% / 21.8M / 3.66
  - resnet50 (V1): 76.13% / 25.6M / 4.09 — (V2 레시피: 80.86%)
  - resnet101 (V1): 77.37% / 44.5M / 7.8 — (V2: 81.89%)
  - resnet152 (V1): 78.31% / 60.2M / 11.51 — (V2: 82.28%)
- **읽는 법**: 18→152로 가면 정확도는 약 8.6%p 오르지만 계산량은 약 6.4배다. 같은 구조라도 **학습 레시피(V1→V2)** 가 바뀌면 resnet50이 resnet152 V1(78.31)을 넘는 80.86이 된다. 즉 깊이만큼 레시피도 중요하다.
- **구조 차이**: 18·34는 3×3 합성곱 두 개짜리 기본 블록, 50 이상은 1×1–3×3–1×1 병목(bottleneck) 블록을 쓴다. torchvision의 resnet50 이상은 stride를 두 번째 3×3에 두는 "ResNet V1.5" 변형이다(문서).
- **고르는 기준(경험칙)**: 데이터가 수천 장 이하이거나 추론 속도·모바일이 중요하면 18/34, 일반 미세조정의 기본값은 50, 정확도가 최우선이고 GPU 여유가 있으면 101/152. 작은 데이터에서 큰 모델이 항상 이기지는 않는다.
- **새 계열과의 비교**: 같은 문서 표에는 EfficientNet·ConvNeXt·ViT 등이 있어 같은 연산량에서 더 높은 정확도를 내는 모델이 많다(여기서 정확한 비교는 하지 않음).

## 그림으로 보기
```mermaid
flowchart LR
  A["resnet18<br/>11.7M · 1.8 GFLOPS"] --> B["resnet34<br/>21.8M"]
  B --> C["resnet50<br/>25.6M · 4.1"]
  C --> D["resnet101<br/>44.5M · 7.8"]
  D --> E["resnet152<br/>60.2M · 11.5"]
```
```mermaid
flowchart TD
  Q{"우선순위?"} -->|"속도·작은 데이터"| S["resnet18/34"]
  Q -->|"균형 기본값"| M["resnet50"]
  Q -->|"최고 정확도"| L["resnet101/152"]
```

## 예시
제조 불량 사진 2,000장을 분류하는 프로젝트: resnet18/50으로 먼저 미세조정해 기준선을 만들고, 정확도가 모자랄 때만 101로 올린다. 추론 서버가 CPU뿐이면 18/34가 현실적이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| resnet18 vs 50 | 기본 블록 vs 병목 블록, 파라미터 11.7M vs 25.6M |
| V1 vs V2 가중치 | 같은 구조·다른 학습 레시피, 정확도 차이 큼 |
| [VGG와 ResNet 비교](#vgg-vs-resnet) | 잔차 연결 유무 |
| 모델 깊이 vs 너비 | 층 수 vs 채널 수 확장(예: Wide ResNet) |

## 더 읽을거리
- [torchvision Models and pre-trained weights](https://docs.pytorch.org/vision/stable/models.html) — 정확도·파라미터 표.
- [torchvision ResNet](https://docs.pytorch.org/vision/stable/models/resnet.html) — 모델 빌더와 V1.5 설명.
