# 파운데이션 vs 지역 모델

> **지역(local) 모델**은 시계열 하나마다 ARIMA·ETS 같은 모델을 따로 맞추고, **파운데이션 모델**은 하나의 사전학습 모델이 여러 시계열을 학습 없이 예측한다. 둘은 비용이 드는 시점이 다르다.

## 쉽게 말하면
지역 모델은 손님마다 옷을 맞추는 양복점이다. 손님이 많으면 재단 시간이 늘지만 체형에 정확히 맞는다. 파운데이션 모델은 수많은 체형을 본 기성복 디자이너라 처음 보는 손님도 바로 입힐 수 있다. 다만 아주 단순한 체형이면 맞춤이 더 정확할 수 있다.

## 자세히
(Chronos 논문 arXiv 2403.07815의 결과·부록을 PDF에서 열어 확인, AutoGluon 문서 확인)
- **지역 모델**: AutoETS, AutoARIMA, AutoTheta 등. 시계열마다 매개변수를 따로 추정하므로 **계산이 예측 시점에 몰린다**. AutoGluon 문서도 Chronos가 "계산이 추론 때 일어나는 ETS·ARIMA 같은 지역 모델처럼 동작한다"고 설명한다(학습 없이 제로샷일 때).
- **정확도(Chronos 논문)**: 학습에 포함된 Benchmark I(15개)에서 큰 Chronos-T5(Base·Large)가 AutoETS·AutoARIMA뿐 아니라 PatchTST·DeepAR 같은 작업별 딥러닝도 앞섰다. 처음 본 Benchmark II(27개)에서도 통계 모델을 **상당히 앞서고**, 작업별로 학습한 최고 딥러닝과는 **비슷한 수준**이라고 한다(논문 자체 평가).
- **단순한 과정에선 지역 모델이 유리**: 논문의 합성 AR 실험에서 AR(1)·AR(2)는 정확히 맞는 AR 모델과 AutoARIMA가 Chronos-T5(Base)보다 MSE가 좋았다. AR(3)·AR(4)로 복잡해지면 Chronos가 AutoARIMA를 앞서고 맞는 차수의 AR 모델과 비슷했다.
- **속도**: 논문은 파운데이션 모델이 작업별 딥러닝 대비 추론이 느릴 수 있어 더 큰 모델은 탐색하지 않았다고 쓴다. AutoGluon 예시에선 Chronos-2가 테스트 예측에 약 6.7초, Chronos-Bolt(small)는 약 0.55초였다.
- **선택 기준(해석)**: 시계열이 수천 개이고 이력이 짧거나 새 상품이라 이력이 없으면 파운데이션, 이력이 길고 규칙이 단순하며 해석이 중요하면 지역 모델, 둘의 앙상블도 흔하다. 어느 쪽이든 기준선(Seasonal Naive)과 반드시 비교한다.

## 그림으로 보기
```mermaid
flowchart TD
    S["시계열 N개"] --> L["지역 모델<br/>N번 맞춤"]
    S --> F["파운데이션 모델<br/>1개로 N개 예측"]
    L --> R1["시점: 시계열마다 적합"]
    F --> R2["시점: 사전학습 1회·추론 N회"]
```
```mermaid
flowchart LR
    Q["이력 길이?"] --> A{"길고 규칙 단순"}
    A -- 예 --> LM["지역 모델 검토"]
    A -- 아니오 --> FM["파운데이션 검토"]
    LM --> E["앙상블·기준선 비교"]
    FM --> E
```

## 예시
```python
# 지역: 시계열마다 적합
from statsforecast import StatsForecast
from statsforecast.models import AutoETS, AutoARIMA
sf = StatsForecast(models=[AutoETS(), AutoARIMA()], freq="D")
# 파운데이션: 학습 없이 한 번에
pred = pipeline.predict_df(df, prediction_length=14)
```
신제품 500개의 첫 달 수요처럼 이력이 없는 경우 지역 모델은 적합이 불가능하고, 파운데이션이 거의 유일한 선택이다(해석).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 지역 모델 | 시계열별 적합, 해석 쉬움 |
| 전역(global) 모델 | 여러 시계열을 함께 학습, 데이터셋마다 학습 필요 |
| 파운데이션 | 사전학습, 새 데이터에 제로샷 가능 |
| 앙상블 | 위 모델들의 예측을 섞음 |

## 더 읽을거리
- [Chronos (arXiv 2403.07815)](https://arxiv.org/abs/2403.07815) — 통계·딥러닝 대비 결과, AR 실험(본문 확인).
- [Forecasting with Chronos-2 (AutoGluon)](https://auto.gluon.ai/dev/tutorials/timeseries/forecasting-chronos.html) — 지역 모델 비유와 실행 시간.
