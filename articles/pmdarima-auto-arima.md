# pmdarima auto_arima

> 파이썬 라이브러리 **pmdarima**의 `auto_arima`는 R의 `auto.arima`와 같은 Hyndman-Khandakar 단계 탐색을 파이썬에서 쓰게 해 주는 함수다. 차분 차수 d를 단위근 검정으로 정하고, 정보 기준이 가장 낮은 ARIMA(또는 SARIMA)를 찾아 **적합된 모형 하나**를 돌려 준다.

## 쉽게 말하면
ARIMA의 (p, d, q) 값을 일일이 넣어 보는 대신 "범위만 알려 주면 알아서 후보를 돌려 보고 제일 좋은 모형을 골라 주는 자동 변속기"다. 편하지만 자동 선택이 항상 최선은 아니므로 결과를 눈으로 확인해야 한다.

## 자세히
(pmdarima 공식 문서의 auto_arima 페이지를 열어 확인; 이 환경에서 설치·실행은 하지 않았다)
- **차수 범위**: `start_p`(기본 2), `max_p`(기본 5) 등으로 p·q의 시작·최대를 정한다.
- **d 결정**: `d`가 None이면 단위근 검정으로 정한다. 기본 검정은 `test='kpss'`(ADF, Phillips–Perron도 선택). 문서는 d를 None으로 두면 실행이 훨씬 길어질 수 있다고 경고한다. R의 Hyndman-Khandakar처럼 d를 먼저 정한다는 점은 같다([Hyndman-Khandakar 알고리즘](#hyndman-khandakar)).
- **정보 기준**: `information_criterion` 기본값은 'aic'. 'bic', 'hqic', 'oob'(훈련에 쓰지 않은 구간으로 점수)도 지원한다(요약에는 'aicc' 언급). R은 AICc를 쓰므로 **기본값이 다르다**는 점에 주의([BIC vs AIC](#bic-vs-aic)).
- **탐색 방식**: `stepwise=True`(기본)는 Hyndman-Khandakar 단계 알고리즘으로 빠르고 과적합 가능성이 낮다고 문서가 설명한다. `stepwise=False`는 범위 전체를 격자 탐색하며 계절 모형에서는 매우 느릴 수 있어 `max_order`·`n_jobs`로 제한·병렬화한다. `random=True`(`stepwise=False` 필요)이면 `n_fits`(기본 10)개의 무작위 후보만 적합한다([단계 탐색 vs 전수 탐색](#stepwise-vs-exhaustive-arima)).
- **계절성**: `seasonal=True`(기본), `m`은 계절 주기(분기 4, 월별 12). m=1이면 seasonal이 False로 취급된다.
- **반환**: 기본은 정보 기준을 최소화하는 **모형 하나**. `return_valid_fits=True`면 유효한 적합 전부의 리스트. 수렴하는 모형이 없으면 ValueError — 정상화하거나 차수 범위를 바꾸라고 안내한다.
- **디버깅**: `trace=True`로 후보별 적합 상태를 출력.
- **쓰는 순서(해석)**: ① 그래프로 추세·계절 확인 ② `auto_arima`로 후보 얻기 ③ 선택 결과의 잔차 진단·교차검증 ④ 결과가 이상하면 d를 직접 지정.

## 그림으로 보기
```mermaid
flowchart TD
    Y["시계열 y"] --> T["단위근 검정 KPSS → d"]
    T --> S["단계 탐색 p·q (stepwise)"]
    S --> I["정보 기준 최소 모형 선택"]
    I --> M["적합된 ARIMA 모형"]
    M --> F["predict·잔차 진단"]
```
```mermaid
flowchart LR
    A["stepwise=True"] --> A1["빠름"]
    B["stepwise=False"] --> B1["격자 탐색·느림"]
    C["random=True"] --> C1["n_fits개 무작위"]
```

## 예시
```python
import pmdarima as pm
model = pm.auto_arima(y, start_p=1, start_q=1, max_p=5, max_q=5,
                      d=None, test="kpss", information_criterion="aicc",
                      seasonal=False, stepwise=True, trace=True)
print(model.summary())
forecast = model.predict(n_periods=12)
```
(`information_criterion="aicc"`는 문서 요약에 언급된 옵션이며 설치 버전에서 지원 여부를 확인할 것.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| pmdarima auto_arima | 파이썬, 기본 기준 AIC |
| R auto.arima | AICc, KPSS로 d 결정 |
| statsmodels ARIMA | 차수를 직접 지정, 자동 탐색 없음 |
| [Hyndman-Khandakar 알고리즘](#hyndman-khandakar) | 둘이 따르는 원 알고리즘 |

## 더 읽을거리
- [pmdarima.arima.auto_arima 문서](https://alkaline-ml.com/pmdarima/modules/generated/pmdarima.arima.auto_arima.html) — 매개변수와 탐색 방식(열어 확인).
