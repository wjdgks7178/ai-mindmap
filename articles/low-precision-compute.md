# 낮은 정밀도 연산

> 숫자를 32비트(FP32) 대신 16비트(FP16·BF16)나 8비트(FP8·INT8) 이하로 표현해 메모리와 연산 시간을 줄이는 기법. 정확도를 크게 잃지 않는 부분만 골라 쓰는 것이 핵심이다.

## 쉽게 말하면
가계부를 쓸 때 원 단위까지 적으면 정확하지만 느리다. 장보기 계산은 "천 원 단위"로 어림해도 충분하다. 다만 월말 결산은 원 단위로 한다. AI도 곱셈·덧셈이 대부분인 큰 행렬 계산은 어림(낮은 정밀도)으로 하고, 오차가 쌓이면 곤란한 부분은 정밀하게 남겨 둔다.

## 자세히
- **FP16**: 부호 1·지수 5·가수 10비트. 최댓값 65,504, 최소 정규값 약 6.1e-5. 범위가 좁아 아주 작은 기울기가 0이 되는 언더플로가 생긴다.
- **BF16**: FP32와 같은 지수 범위라 변환이 쉽고 손실 스케일링이 대체로 필요 없다. 하드웨어 지원은 Ampere부터, FP16은 Pascal부터(NVIDIA Transformer Engine 문서).
- **혼합 정밀도 학습**: FP32 "마스터 가중치"를 따로 두고, 순전파·역전파는 16비트 사본으로 하며 갱신은 FP32 사본에 적용한다.
- **손실 스케일링(FP16)**: 손실에 S를 곱해 역전파하고 갱신 전 S로 나눠 작은 기울기를 보호한다. 동적 방식은 오버플로 시 갱신을 건너뛰고 S를 절반으로, 2,000번 연속 정상이면 2배로 올린다. NVIDIA 예에서 SSD 기울기의 31%가 0이 되었다고 한다.
- **FP32로 남기는 연산**: softmax·배치정규화 통계 같은 큰 합산, 손실(크로스 엔트로피), 지수 함수, 가중치 갱신.
- **더 낮은 형식**: FP8·MXFP8·NVFP4는 값의 범위를 맞추는 스케일링 계수가 필요하며, Transformer Engine이 레시피(DelayedScaling 등)로 관리한다. INT8은 주로 추론 양자화에서 쓴다(이 글의 출처에서 직접 확인한 것은 아님).
- **효과(NVIDIA 문서, V100 시대 수치)**: 메모리·이동량 절반, Tensor Core는 FP32 대비 최대 8배 처리량, 모델별 학습 가속 ResNet-50 3.47배, BERT 1.94배, 최대 약 3배 수준. 레이어 차원이 8의 배수여야 잘 돈다. 최신 GPU 수치는 다르다.

## 그림으로 보기
```mermaid
flowchart LR
    M["FP32 마스터 가중치"] --> C["16비트 사본"]
    C --> F["순전파·역전파<br/>Tensor Core"]
    F --> G["기울기 x 스케일 해제"]
    G --> U["FP32 마스터 갱신"]
    U --> M
```

```mermaid
flowchart LR
    A["FP32 32비트<br/>정밀·느림"] --> B["BF16·FP16 16비트"] --> C["FP8 8비트"] --> D["FP4 4비트<br/>빠름·오차 큼"]
```

## 예시
- PyTorch에서 `torch.autocast`로 BF16을 켜면 코드 몇 줄로 학습이 빨라진다. FP16이면 `GradScaler`를 함께 쓴다.
- 교육에서는 "같은 모델을 FP32·BF16로 돌려 속도·메모리·정확도를 비교"하는 실습으로 정밀도와 비용의 거래를 보여 준다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 낮은 정밀도 연산 | 숫자 표현 비트를 줄여 계산 |
| 양자화 | 주로 학습된 가중치를 저장·추론용으로 저비트화 |
| [Tensor Core](#tensor-core) | 낮은 정밀도 행렬곱을 빠르게 하는 하드웨어 |
| FP16 대 BF16 | FP16은 정밀하나 범위 좁음, BF16은 범위 넓고 정밀도 낮음 |

## 더 읽을거리
- [NVIDIA Mixed Precision Training Guide](https://docs.nvidia.com/deeplearning/performance/mixed-precision-training/index.html) — FP16 형식, 손실 스케일링, 마스터 가중치, 속도 수치.
- [Transformer Engine: Low precision training](https://docs.nvidia.com/deeplearning/transformer-engine/user-guide/features/low_precision_training/introduction/introduction.html) — BF16·FP8·NVFP4 개요.
