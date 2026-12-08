# 혼합 정밀도와 손실 스케일링

> 연산은 float16·bfloat16으로 빠르게, 가중치 갱신은 float32로 정확하게 하는 학습 방식. float16에서는 작은 기울기가 0이 되지 않도록 손실에 큰 수를 곱했다가 나누는 **손실 스케일링**을 함께 쓴다.

## 쉽게 말하면
작은 글씨는 복사기를 확대해서 복사해야 흐려져 사라지지 않는다. 기울기는 아주 작은 숫자라 float16이라는 거친 복사기를 거치면 지워진다. 그래서 먼저 모두 S배 키워 복사하고, 나중에 S로 나눠 원래 크기로 되돌린다.

## 자세히
(NVIDIA Mixed Precision Training 문서 기준)
- **float16**: 부호 1·지수 5·가수 10비트. 정상 수의 최솟값 약 6.10e-5, 비정규 수 최솟값 약 5.96e-8. 그보다 작은 기울기는 0으로 반올림된다. 문서의 사례: SSD 활성값 기울기의 31%가 0이 되어 학습이 발산.
- **손실 스케일링**: 손실에 S를 곱한 뒤 역전파하면 연쇄 법칙으로 모든 기울기가 S배가 된다. 가중치를 갱신하기 *전에* S로 나눠 원래 크기로 복원(기울기 클리핑 전에).
- **FP32 마스터 가중치**: FP32 원본을 두고 매 반복 FP16 사본으로 순·역전파, 갱신은 FP32에. 이유는 갱신량이 가중치보다 훨씬 작아 [기계 엡실론](#machine-epsilon) 아래로 "흡수"되기 때문.
- **FP32 유지 연산**: 배치 정규화 통계·softmax 같은 큰 합산은 FP32로.
- **동적 손실 스케일링**: 큰 S로 시작 → 기울기에 Inf/NaN이 나오면 S를 절반으로 줄이고 그 스텝은 건너뜀 → N회(문서 FAQ 기본 2,000) 연속 문제없으면 S를 2배.
- **bfloat16은 대개 필요 없음**: 지수가 8비트(float32와 같은 범위)라 작은 값이 덜 사라진다(해석). 대신 정밀도가 낮다.
- 관련 오차 개념: [상쇄 오차](#catastrophic-cancellation), [그래디언트 체크](#gradient-checking)는 float64로 하라는 이유와 같은 뿌리.

## 그림으로 보기
```mermaid
flowchart LR
    W32["FP32 마스터 가중치"] --> W16["FP16 사본"]
    W16 --> F["순전파 FP16"]
    F --> L["손실 × S"]
    L --> B["역전파 FP16"]
    B --> D["기울기 ÷ S"]
    D --> U["FP32 가중치 갱신"]
    U --> W32
```

```mermaid
flowchart TD
    S["S 시작: 크게"] --> O{"Inf/NaN?"}
    O -->|"예"| H["S 절반, 이 스텝 건너뜀"]
    O -->|"아니오 N회"| X["S 2배"]
    H --> S
    X --> S
```

## 예시
```python
import torch
scaler = torch.amp.GradScaler("cuda")
with torch.autocast("cuda", dtype=torch.float16):
    loss = model(x).loss
scaler.scale(loss).backward()
scaler.step(opt); scaler.update()
```
- 교육 포인트: "빠르게 하되 위험한 곳만 정밀하게" 전략으로 비용 절감 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 혼합 정밀도 | 연산 정밀도를 부분마다 다르게 |
| 손실 스케일링 | fp16 기울기 언더플로 방지용 곱셈 |
| 양자화 | 추론·저장용으로 비트 수를 낮춤, 학습 정밀도 조정과 별개 |
| [bfloat16과 float16](#bfloat16-vs-float16) | 범위 vs 정밀도 선택 |

## 더 읽을거리
- [NVIDIA Training with Mixed Precision](https://docs.nvidia.com/deeplearning/performance/mixed-precision-training/index.html) — 손실 스케일링, 마스터 가중치, 동적 스케일링 절차(앞 부분 위주로 읽음).
