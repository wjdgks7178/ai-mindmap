# RMSSE

> MASE의 제곱 버전. 예측 오차를 제곱해 평균하고 훈련 구간 나이브 예측의 제곱 오차 평균으로 나눈 뒤 제곱근을 취한다. 큰 오차를 더 엄하게 벌주면서도 단위가 없어 서로 다른 시계열을 비교할 수 있다.

## 쉽게 말하면
MASE는 "평균 오차가 나이브의 몇 배냐"인데, 오차가 크게 튀는 날을 별로 벌주지 않는다(절댓값). RMSSE는 큰 실수를 제곱해서 더 크게 벌주는 점수다. 시험에서 "한 문제를 크게 틀린 것"을 더 아프게 채점하는 방식이다.

## 자세히
(sktime 문서 `MeanSquaredScaledError`와 `MeanAbsoluteScaledError`, 직접 코드 실행으로 확인)
- sktime은 MSSE를 "MASE의 제곱 변형"이라 설명한다. `square_root=True`이면 RMSSE, 기본 False이면 MSSE. 최솟값 0이 최선. 훈련 데이터로 오차를 정규화(`y_train` 필요)하며, 훈련 시계열이 완전히 평평하지 않으면 무한대·정의 불가가 생기지 않는다(평평하면 inf 대신 큰 값). `sp`는 계절 주기(기본 1).
- 문서는 분모 공식을 명시하지 않는다. **직접 확인**: 훈련 100,102,101,105,107,110, 시험 실제 112,113, 예측 111,115에서 sktime RMSSE=0.6063이고, 직접 √(mean(e²)/mean((훈련 1차 차분)²)) = √(2.5/6.8) ≈ 0.6063으로 일치했다. 같은 데이터의 MASE는 0.625(둘 다 1보다 작아 나이브보다 나음).
- 즉 **RMSSE = √( mean(시험 오차²) / mean(훈련 구간 나이브 오차²) )** (sp=1일 때). 계절 데이터는 sp=m으로 계절 나이브 기준.
- **M5 대회**: sktime 문서가 참고문헌으로 M5 가이드라인을 인용한다(구체적 사용법은 이 페이지에 없음).
- **MASE와의 차이**: MASE는 절대 오차(중앙값 지향), RMSSE는 제곱 오차(평균 지향). 큰 이상치 오차에 RMSSE가 더 민감하다. 어느 쪽을 쓸지는 비즈니스의 "큰 실수 비용"에 맞춘다(해석). 둘 다 [간헐 수요](#intermittent-demand)처럼 0이 많은 데이터에서 MAPE의 대안이다.

## 그림으로 보기
```mermaid
flowchart LR
    E["시험 오차 제곱 평균"] --> D["÷"]
    N["훈련 나이브 오차 제곱 평균"] --> D
    D --> R["√ → RMSSE"]
```
```mermaid
flowchart TD
    V["RMSSE < 1"] --> A["나이브보다 나음"]
    W["RMSSE > 1"] --> B["나이브보다 나쁨"]
```

## 예시
상품 3만 개 매출 예측을 비교할 때 상품별 RMSSE를 구해 평균(또는 매출 가중 평균)하면 단위·규모가 다른 상품들을 하나의 점수로 요약할 수 있다. 큰 오차가 재고 손실로 직결된다면 MASE 대신 RMSSE를 쓴다.

## 헷갈리는 것과 비교
| 지표 | 오차 | 특징 |
|---|---|---|
| RMSE | 제곱 | 단위 있음 |
| [MASE](#mase-metric) | 절대 | 나이브 대비, 단위 없음 |
| RMSSE | 제곱 | 나이브 대비, 큰 오차에 민감 |
| MAPE | % | 0 근처 불안정 |

## 더 읽을거리
- [sktime: MeanSquaredScaledError](https://www.sktime.net/en/stable/api_reference/auto_generated/sktime.performance_metrics.forecasting.MeanSquaredScaledError.html) — MSSE·RMSSE, `square_root`, `sp`.
- [sktime: MeanAbsoluteScaledError](https://www.sktime.net/en/stable/api_reference/auto_generated/sktime.performance_metrics.forecasting.MeanAbsoluteScaledError.html) — MASE 분모와 `sp`.
