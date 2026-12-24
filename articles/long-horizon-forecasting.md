# 장기 예측

> 한참 먼 미래(예: 수백 시점 앞)까지 한꺼번에 예측하는 문제(LTSF). 가까운 미래보다 불확실성이 크고, 모델이 정말 시간 구조를 이해하는지 시험하는 무대가 된다.

## 쉽게 말하면
내일 날씨는 오늘과 비슷해서 맞히기 쉽다. 한 달 뒤 날씨는 계절 흐름과 큰 순환을 알아야 한다. 장기 예측은 "한 달 뒤"를 맞히는 일이라 단기 요령으로는 안 되고, 긴 과거에서 느린 패턴(추세·계절)을 읽어 내야 한다.

## 자세히
(논문 "Are Transformers Effective for Time Series Forecasting?" arXiv 2205.13504를 PDF에서 열어 확인)
- **논쟁의 출발**: 2020년대 초 Informer·Autoformer·FEDformer 같은 복잡한 트랜스포머가 장기 예측을 휩쓸었다. 이 논문은 **한 층짜리 선형 모델(LTSF-Linear)** 이 아홉 개 벤치마크에서 대부분 최신 트랜스포머를 앞선다고 보고했다. FEDformer 대비 다변량 예측에서 **20~50% 개선**이라고 한다.
- **원인 가설(저자 주장)**: 셀프 어텐션은 순서에 둔감(순열 불변)해서 위치 인코딩을 써도 **시간 순서 정보가 손실**된다고 본다.
- **변형**: **DLinear** = 이동평균으로 추세와 나머지(계절)를 분해한 뒤 각각 선형층을 적용해 더함. **NLinear** = 입력에서 마지막 값을 빼고 선형층을 거친 뒤 다시 더해 분포 이동을 다룸.
- **관찰 창(look-back) 실험**: 창 길이 L을 24~720으로 바꾸며 T=720 예측을 했더니, 기존 트랜스포머는 L이 커져도 성능이 나빠지거나 제자리인 반면 LTSF-Linear는 L이 커질수록 크게 좋아졌다. 저자들은 기존 트랜스포머가 긴 입력에서 정보 대신 시간적 잡음에 과적합한다고 해석한다.
- **이후 흐름(해석)**: 패칭·채널 독립을 쓴 PatchTST처럼 트랜스포머 쪽에서도 긴 창을 활용하는 설계가 나왔다([시계열 패치 임베딩](#patch-embedding-ts)). 파운데이션 모델은 긴 문맥(TimesFM 2.5 16k, Chronos-3 32,768)으로 이 방향을 잇는다.
- **평가 팁(해석)**: 장기 벤치마크에서 점수 차가 작으면 단순 기준선(선형·Seasonal Naive)을 반드시 함께 보고한다.

## 그림으로 보기
```mermaid
flowchart LR
    A["입력 창 L"] --> M["모델"]
    M --> B["예측 길이 T<br/>96~720"]
    B --> C["멀수록 불확실"]
```
```mermaid
flowchart TD
    X["입력"] --> T["이동평균으로 분해"]
    T --> Tr["추세 → 선형층"]
    T --> Se["나머지(계절) → 선형층"]
    Tr --> S["더하기"]
    Se --> S
    S --> Y["DLinear 예측"]
```

## 예시
```python
import torch.nn as nn
class NLinear(nn.Module):
    def __init__(self, L, T):
        super().__init__(); self.fc = nn.Linear(L, T)
    def forward(self, x):             # x: (batch, L)
        last = x[:, -1:]
        return self.fc(x - last) + last
```
논문 설명(마지막 값 빼고 선형층 후 복원)을 짧게 옮긴 것이다. 직접 학습하지는 않았다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 단기 예측 | 가까운 미래, 최근 값 의존 |
| 장기 예측 | 먼 미래, 추세·계절 구조 필요 |
| DLinear | 분해+선형 |
| NLinear | 마지막 값 정규화+선형 |

## 더 읽을거리
- [Are Transformers Effective for Time Series Forecasting? (arXiv 2205.13504)](https://arxiv.org/abs/2205.13504) — LTSF-Linear, 창 길이 실험(본문 확인).
