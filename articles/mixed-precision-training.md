# 혼합 정밀도 학습

> 학습에서 가중치·활성값·그래디언트의 계산은 **16비트(반정밀도)** 로 하고, **32비트 "주 사본" 가중치**를 따로 두어 업데이트를 누적하는 방식. 메모리를 거의 절반으로 줄이고 속도를 올리면서 학습이 무너지지 않게 한다.

## 쉽게 말하면
계산은 거친 자(눈금 큰 자)로 빠르게 하되, 최종 기록은 정밀한 장부(32비트)에 적는 방식이다. 거친 자는 작은 변화를 놓치기 쉬워서, 놓치는 부분을 보정하는 요령(손실 스케일링)을 같이 쓴다.

## 자세히
(Micikevicius 외 "Mixed Precision Training"(arXiv 1710.03740, 2017-10-10 제출, ICLR 2018)의 초록과 Hugging Face "GPU memory usage" 문서를 2026-12-13에 읽었다.)
- **핵심 방법(논문 초록)**: 가중치, 활성값, 그래디언트를 **IEEE 반정밀도(FP16)** 로 저장한다. 업데이트가 쌓이는 **단정밀도(FP32) 가중치 사본**을 유지하고 그것을 반정밀도로 반올림해 학습에 쓴다.
- **손실 스케일링(논문 초록)**: 반정밀도 그래디언트는 너무 작은 값이 0이 되며 정보를 잃기 쉬워서, **손실에 큰 수를 곱했다가** 그래디언트를 되돌리는 방식으로 이를 보완한다. (세부 구현은 초록에 없고, 일반적으로 그래디언트 계산 전 손실을 스케일하고 업데이트 전 나눈다.)
- **효과(논문 초록)**: 딥러닝 모델의 **메모리 소비를 거의 2배 줄일 수 있고**, CNN·RNN·GAN 등 여러 모델에서 작동한다고 한다. 정확도 손실 여부의 세부는 초록만으로는 확인되지 않았다.
- **메모리 구성(HF 문서)**: 혼합 정밀도에서 가중치는 fp16 사본 2바이트와 fp32 주 사본 4바이트를 합쳐 파라미터당 **6바이트**다. 활성값은 fp16/bf16으로 저장된다. 이 때문에 "가중치 메모리가 절반"이라기보다 **활성값·연산 대역폭이 줄어 전체가 빨라지고 가벼워진다**고 보는 편이 정확하다(해석). 전체 메모리 구성은 [학습 메모리 배수](#training-memory-multiplier) 참고.
- **fp16 vs bf16(일반 지식)**: bf16은 지수 범위가 fp32와 같아 **손실 스케일링이 보통 필요 없다**. fp16은 범위가 좁아 스케일링이 중요하다. 최신 GPU는 bf16을 널리 지원한다. 자세한 형식은 [수치 정밀도 fp16·bf16](#numerical-precision-fp16-bf16).
- **프레임워크에서(제안)**: PyTorch의 `torch.autocast`와 `GradScaler`, Hugging Face Trainer의 `bf16=True`/`fp16=True` 옵션이 이 기법을 자동으로 적용한다.

## 그림으로 보기
```mermaid
flowchart LR
  M["FP32 주 가중치"] -->|"반올림"| H["FP16 가중치"]
  H --> F["순전파·역전파 FP16"]
  F --> G["FP16 그래디언트<br/>손실 스케일링 적용"]
  G -->|"되돌린 값으로 업데이트"| M
```
```mermaid
flowchart TD
  S["작은 그래디언트"] --> U["FP16에선 0으로 사라질 수 있음"]
  U --> L["손실에 큰 수를 곱해 보호"]
```

## 예시
```python
import torch
scaler = torch.cuda.amp.GradScaler()          # fp16일 때 손실 스케일링
for x, y in loader:
    with torch.autocast("cuda", dtype=torch.float16):
        loss = model(x, y)
    scaler.scale(loss).backward()
    scaler.step(optimizer); scaler.update(); optimizer.zero_grad()
```
- bf16이라면 `dtype=torch.bfloat16`으로 두고 GradScaler 없이도 보통 학습된다.
- 교육 소재: 같은 모델을 fp32와 혼합 정밀도로 돌려 메모리와 시간, 손실 곡선을 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [수치 정밀도 fp16·bf16](#numerical-precision-fp16-bf16) | 형식의 차이. 혼합 정밀도는 그것들을 섞는 학습 방식 |
| 양자화 | 추론용 저비트 저장(보통 정수). 혼합 정밀도는 학습용 |
| [학습 메모리 배수](#training-memory-multiplier) | 학습 메모리가 모이는 구성 |
| [손실 스케일링](#loss-scaling) | fp16 그래디언트가 사라지는 문제를 막는 구성 요소 |

## 더 읽을거리
- [Mixed Precision Training (arXiv 1710.03740)](https://arxiv.org/abs/1710.03740) — FP16+FP32 주 사본, 손실 스케일링, 메모리 약 2배 절감(초록 직접 읽음).
- [GPU memory usage (Hugging Face)](https://huggingface.co/docs/transformers/model_memory_anatomy) — 혼합 정밀도 메모리 구성(직접 읽음).
