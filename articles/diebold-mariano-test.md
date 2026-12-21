# 디볼드-마리아노 검정

> 두 예측 모델의 오차 차이가 "우연이 아니라 진짜 차이"인지 가리는 통계 검정. MAE나 MSE가 조금 달라도 표본이 작으면 그 차이가 운일 수 있기 때문이다.

## 쉽게 말하면
두 학생이 모의고사에서 점수가 82점과 80점이었다고 "A가 더 잘한다"고 단정하기 어렵다. 시험을 더 쳐 보면 뒤집힐 수 있다. DM 검정은 "두 예측의 손실 차이의 평균이 0이라는 가정(실력 동일)을 기각할 만큼 차이가 큰가"를 묻는다.

## 자세히
(statsmodels `diebold_mariano_test` 문서와 검색 요약 기준)
- **귀무가설**: 두 예측의 정확도가 같다. 손실 차이 d(t) = g(y(t), 예측A(t)) − g(y(t), 예측B(t))의 기대값이 0. 검정통계량은 귀무 하에서 점근적으로 표준정규분포를 따른다.
- **함수**(statsmodels): `diebold_mariano_test(y, forecast_a, forecast_b, *, lags=None, criterion='mse', power=2, harvey_adj=False, horizon=1, alternative='two-sided', kernel='bartlett')`. `criterion`은 mse·mad/mae·mape·poly 또는 사용자 정의 손실(예: QLIKE). `alternative='larger'`는 d의 평균>0 곧 **B가 더 정확**, `'smaller'`는 A가 더 정확. `horizon`은 예측 기간으로, 다단계 예측의 오차 자기상관을 반영하는 HAC 분산의 시차 수 기본값(max(horizon−1, ⌈n^(1/3)⌉))을 정한다.
- **하비-레이본-뉴볼드(HLN) 소표본 보정**(`harvey_adj=True`): 통계량에 √((T+1−2h+h(h−1)/T)/T)를 곱하고 t분포(자유도 T−1)로 p값을 구한다. 표본이 작을 때 원래 검정이 과도하게 기각하는 문제(크기 왜곡)를 줄인다. 다만 이 보정은 손실 차이가 독립일 때만 이론적으로 정당화되고 자기상관이 있으면 경험적 개선일 뿐이다.
- **주의**: 원래 DM은 손실 차이가 정상(stationary)이라고 가정한다. 손실 차이의 평균이 시간에 따라 변하면 신뢰하기 어렵다(Harvey·Leybourne·Zu, 2024 인용 논문). 동일한 예측이면(손실 차이 상수) 오류가 난다.
- **직접 해 본 예**(통계 라이브러리 실행): 랜덤 워크 120개. 예측 A = 나이브 + 소음(σ=0.2), 예측 B = 나이브. MSE는 A 0.995, B 0.918로 A가 나쁘지만 DM 통계량 1.58, p=0.114 — 5% 수준에서 유의하지 않다. 즉 "B가 더 낫다"는 증거로는 부족하다. 점수 차이가 작으면 표본을 늘리거나 롤링 원점으로 더 많은 평가를 한다.

## 그림으로 보기
```mermaid
flowchart LR
    E1["모델 A 오차"] --> D["손실 차이 d(t)"]
    E2["모델 B 오차"] --> D
    D --> T["평균 ÷ 표준오차 = 통계량"]
    T --> P["p값"]
```
```mermaid
flowchart TD
    P2{"p < 0.05?"}
    P2 -->|"예"| A["정확도 차이가 유의"]
    P2 -->|"아니오"| B["차이가 우연일 수 있음"]
```

## 예시
신규 수요 예측 모델이 나이브보다 MAE가 3% 낮다는 결과가 나왔다. 일 120일 평가에서 DM 검정 p=0.31이면 "개선은 우연일 수 있다"고 판단해 도입을 보류하고, 평가 기간을 더 늘려 재검정한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MAE·RMSE 비교 | 점수 차이만 봄 |
| DM 검정 | 차이의 통계적 유의성 |
| [롤링 원점 평가](#rolling-origin-evaluation) | 평가 표본을 늘리는 방법 |
| [스킬 점수](#skill-score-forecast) | 개선 폭(유의성은 별도) |

## 더 읽을거리
- [statsmodels: diebold_mariano_test](https://www.statsmodels.org/dev/generated/statsmodels.tsa.stattools.diebold_mariano_test.html) — 함수 시그니처와 HLN 보정.
