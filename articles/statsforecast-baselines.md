# statsforecast 기준선 모델

> Nixtla의 파이썬 라이브러리 statsforecast에는 Naive·SeasonalNaive·RandomWalkWithDrift·HistoricAverage·WindowAverage처럼 기준선 예측 모델이 클래스로 들어 있다. 새 모델을 평가하기 전에 이것들부터 돌려 본다.

## 쉽게 말하면
마라톤 기록을 줄였다고 말하려면 먼저 내 평소 기록이 필요하다. 기준선 모델은 "평소 기록"을 한 줄 코드로 뽑아 주는 도구다.

## 자세히
(Nixtla statsforecast 문서 "models" 페이지 기준, 열람한 앞 10만 자)
| 클래스 | 시그니처 | 설명 |
|---|---|---|
| `Naive` | `Naive(alias='Naive', prediction_intervals=None)` | 마지막 값 → [나이브](#naive-forecast-formula) |
| `SeasonalNaive` | `SeasonalNaive(season_length, alias=..., prediction_intervals=None)` | 같은 계절의 마지막 값. `season_length` 필수 |
| `RandomWalkWithDrift` | `RandomWalkWithDrift(alias='RWD', ...)` | 첫-끝 기울기 연장 → [표류](#drift-method-forecast) |
| `HistoricAverage` | `HistoricAverage(...)` | 과거 평균 |
| `WindowAverage` | `WindowAverage(window_size, ...)` | 최근 window_size개 평균. 미래 구간에는 `prediction_intervals`(ConformalIntervals) 필요 |
- `season_length`는 단위 시간당 관측 수(예: 시간 데이터 하루 주기 24). 계절 윈도 평균은 `SeasonalWindowAverage(season_length, window_size, ...)`.
- 모든 모델의 `predict(h, X=None, level=None)`: h는 예측 기간, `level`은 0~100의 신뢰 수준 목록. 반환은 `mean`과 `level_*` 항목이 든 딕셔너리. `predict_in_sample(level=None)`도 같다.
- `prediction_intervals` 인자에 `ConformalIntervals`를 주면 컨포멀 예측 구간을 쓰고, `None`이면 모델 고유 구간을 쓴다.
- 실무에서는 `StatsForecast(models=[...], freq=...)` 래퍼로 여러 모델과 여러 시계열을 한꺼번에 돌린다(해석, 이 페이지에서 직접 확인하지 않음).

## 그림으로 보기
```mermaid
flowchart LR
    D["시계열 데이터"] --> B["기준선 모델들"]
    B --> N["Naive"]
    B --> S["SeasonalNaive"]
    B --> R["RandomWalkWithDrift"]
    B --> H["HistoricAverage"]
    N --> E["오차 비교"]
    S --> E
    R --> E
    H --> E
```
```mermaid
flowchart TD
    A["새 모델"] --> C{"가장 좋은 기준선보다 나은가?"}
    C -->|"예"| Y["도입 검토"]
    C -->|"아니오"| X["기준선 사용"]
```

## 예시
```python
from statsforecast.models import Naive, SeasonalNaive, RandomWalkWithDrift
models = [Naive(), SeasonalNaive(season_length=12), RandomWalkWithDrift()]
# 각 모델: fit 후 predict(h=12, level=[80, 95])
```
월별 데이터에서 계절 나이브가 가장 이긴다면 새 모델도 그것보다 낫다는 것을 보여야 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기준선 모델 | 단순하고 비교용 |
| ARIMA·ETS | 통계 모델 |
| Chronos 등 파운데이션 모델 | [제로샷 예측](#zero-shot-forecasting) |
| [MASE](#mase-metric) | 기준선 대비 오차 지표 |

## 더 읽을거리
- [statsforecast: models](https://nixtlaverse.nixtla.io/statsforecast/src/core/models.html) — 클래스 시그니처와 `level`.
