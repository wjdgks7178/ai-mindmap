# FP32 마스터 가중치

> 혼합 정밀도 학습에서 가중치의 **32비트 원본 사본**을 따로 보관하고, 순전파·역전파는 16비트 사본으로 하되 **갱신은 32비트 사본에** 적용하는 방식. 작은 갱신값이 16비트에서 사라지는 문제를 막는다.

## 쉽게 말하면
통장 원장은 원 단위로 정확히 관리하고, 장보기 계산은 천 원 단위로 어림하는 것과 같다. 어림 계산 결과를 바로 원장에 덮어쓰면 소액이 계속 사라지므로 원장은 정밀하게 유지한다.

## 자세히
(NVIDIA Mixed Precision Training Guide, Transformer Engine 문서 기준)
- **절차**: 매 반복마다 FP32 마스터 복사본에서 FP16 사본을 만들고, 이 사본으로 순전파·역전파를 수행한 뒤 기울기로 **FP32 복사본**을 갱신한다.
- **왜 필요한가**: FP16은 부호 1·지수 5·가수 10비트이며 최댓값 65,504, 최소 정규값 약 6.1e-5, 최소 비정규값 약 5.96e-8이다. 작은 갱신량이 16비트 가중치에 더해지면 표현 범위·정밀도 한계로 사라질 수 있다(해석: 가중치가 클수록 작은 갱신이 무시되기 쉬움).
- **Transformer Engine 문서의 서술**: "해법은 가중치의 마스터 사본을 FP32로 유지하는 것이다. 학습 중 가중치는 순전파·역전파를 위해 낮은 정밀도로 변환되지만 기울기 갱신은 전정밀도 마스터에 적용된다." FP16 학습은 FP32 마스터 가중치와 손실 스케일링이 필요하고, BF16 실행은 스케일러를 생략하는 예제가 있다.
- **FP32로 유지되는 연산**: 큰 합산(배치정규화 통계, softmax), 크로스 엔트로피·L1 손실, 지수, 가중치 갱신 자체(NVIDIA 가이드).
- **메모리 비용**(해석): 32비트 사본이 추가로 필요해 가중치 메모리가 단순 16비트보다 많지만 활성값·연산을 16비트로 하는 이득이 더 크다. 옵티마이저 상태까지 포함한 정확한 메모리 계산은 이 출처에 없다.
- **PyTorch에서**: autocast는 연산 정밀도를 정하고 모델과 옵티마이저를 기본 정밀도로 만드는 구조이므로 마스터 가중치와 같은 방향이다([자동 혼합 정밀도 AMP](#amp)).

## 그림으로 보기
```mermaid
flowchart LR
    M["FP32 마스터 가중치"] --> C["FP16 사본"] --> F["순전파·역전파"] --> G["기울기"] --> U["FP32 마스터 갱신"]
    U --> M
```

```mermaid
flowchart TD
    A["작은 갱신값 1e-8"] --> B["FP16에 더하면 소실 위험"]
    A --> C["FP32 마스터에 더하면 보존"]
```

## 예시
- PyTorch에서 `torch.autocast`와 `GradScaler`를 쓰면 모델 파라미터는 기본 정밀도(FP32)로 남고 연산만 16비트로 수행된다. 교육에서는 "왜 모델을 `.half()`로 바꾸면 위험한가"를 이 개념으로 설명한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FP32 마스터 가중치 | 갱신용 정밀 원본 |
| FP16 사본 | 계산용 빠른 복사본 |
| [손실 스케일링](#loss-scaling) | 기울기 언더플로 방지 |
| [낮은 정밀도 연산](#low-precision-compute) | 상위 개념 |

## 더 읽을거리
- [NVIDIA Mixed Precision Training Guide](https://docs.nvidia.com/deeplearning/performance/mixed-precision-training/index.html) — 마스터 가중치, FP16 범위, FP32 유지 연산.
- [Transformer Engine: Low precision training](https://docs.nvidia.com/deeplearning/transformer-engine/user-guide/features/low_precision_training/introduction/introduction.html) — 마스터 사본 설명과 FP16·BF16 차이.
