# Ljung-Box 검정 (ARIMA 잔차)

> 모형 적합 후 **잔차에 남은 자기상관이 없는지**(백색 잡음인지) 여러 시차를 한꺼번에 검정하는 포트맨토 검정. ARIMA 진단에서 필수다.

## 쉽게 말하면
모형이 패턴을 다 잡아냈다면 남은 오차는 "찍힌 점"처럼 무작위여야 한다. 오차에 규칙이 남아 있으면 모형이 놓친 정보가 있다는 뜻이다. Ljung-Box는 그 규칙이 있는지 한 번에 확인하는 체크다.

## 자세히
(FPP3 9.7 기준)
- **귀무가설**: 잔차가 백색 잡음(자기상관 없음). p값이 작으면 모형이 부족하다는 신호.
- **자유도**: ℓ − K. ℓ은 검정에 쓴 시차 수, K는 AR+MA 모수 수(비계절은 p+q). fable의 `ljung_box`에선 `dof` 인자로 넘긴다.
- **ACF 그림과 병행**: 잔차 ACF가 신뢰 구간 안에 있는지 같이 본다.
- **위치**: [Hyndman-Khandakar 알고리즘](#hyndman-khandakar)은 이 검사를 하지 않는다. 알고리즘이 고른 모형도 잔차를 직접 점검해야 한다.
- 통과 못 하면 p·q를 늘리거나 변환·계절 항을 검토한다(해석).

## 그림으로 보기
```mermaid
flowchart TD
    F["모형 적합"] --> R["잔차 계산"]
    R --> L["Ljung-Box + 잔차 ACF"]
    L --> Q{"p값 큰가?"}
    Q -->|"예"| OK["백색 잡음: 사용"]
    Q -->|"아니오"| NG["모형 수정"]
    NG --> F
```
```mermaid
flowchart LR
    R2["잔차"] --> A1["시차 1~ℓ 자기상관 합산"] --> S2["Q 통계량"]
```

## 예시
```r
fit |> augment() |> features(.innov, ljung_box, lag = 10, dof = 3)
```
```python
from statsmodels.stats.diagnostic import acorr_ljungbox
acorr_ljungbox(resid, lags=[10], model_df=3)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Ljung-Box | 잔차 전체 시차의 자기상관 검정 |
| [KPSS](#kpss-test) | 원계열의 정상성 검정 |
| [AICc](#aicc) | 모형 간 비교 기준 |

## 더 읽을거리
- [FPP3 9.7 ARIMA modelling in fable](https://otexts.com/fpp3/arima-r.html) — 잔차 진단과 dof.
