# KPSS+ADF 병용

> **ADF(귀무가설 = 단위근)와 KPSS(귀무가설 = 정상)는 가설이 서로 반대**라서, 두 검정을 함께 돌려 결과가 일치하는지 보면 단독 검정보다 판단이 안정된다. 결과 조합 네 가지 중 두 가지만 결론이 분명하다.

## 쉽게 말하면
의사 두 명에게 따로 진단받는 것과 같다. 한 명은 "병이 있다고 가정하고 아니라는 증거를 찾는" 방식, 다른 한 명은 "건강하다고 가정하고 병의 증거를 찾는" 방식이다. 두 의사가 같은 결론을 내면 믿을 만하고, 갈리면 추가 검사가 필요하다.

## 자세히
(statsmodels adfuller 문서와 pmdarima ndiffs 문서를 열어 확인한 가설 정의, 조합 분포는 직접 시뮬레이션)
- **가설**: ADF H₀ = 단위근 있음(기각하면 정상 쪽). KPSS H₀ = 정상(기각하면 차분 필요 쪽). ndiffs는 두 검정을 옵션으로 지원한다([ndiffs](#ndiffs)).
- **네 가지 조합(해석)**:

| ADF | KPSS | 해석 |
|---|---|---|
| 단위근 기각 | 정상 기각 못함 | **정상**으로 판단 |
| 단위근 기각 못함 | 정상 기각 | **단위근(차분 필요)**으로 판단 |
| 둘 다 기각 | | 충돌 — 추세·구조 변화·분포 가정 위반 가능 |
| 둘 다 기각 못함 | | 증거 부족 — 표본·검정력 문제 |
- **시뮬레이션(AR(1), T=200, 5% 수준, 반복 200번, 상수 포함)**:

| φ | 둘 다 정상 | 둘 다 단위근 | 충돌(둘 다 기각) | 증거 부족(둘 다 기각 못함) |
|---|---|---|---|---|
| 0.5 | 0.93 | 0.00 | 0.07 | 0.00 |
| 0.9 | 0.65 | 0.08 | 0.20 | 0.07 |
| 0.97 | 0.10 | 0.55 | 0.07 | 0.28 |
| 1.0 | 0.03 | 0.81 | 0.03 | 0.14 |

  φ=0.5는 93%에서 올바르게 정상, φ=1.0은 81%에서 올바르게 단위근으로 일치한다. 경계 근처(φ=0.9, 0.97)는 **일치하지 않는 비율이 높아**(φ=0.9에서 충돌 20%, φ=0.97에서 증거 부족 28%) 두 검정이 모두 흔들린다. φ=0.97은 실제로 정상인데도 55%에서 "둘 다 단위근"이라고 말한다.
- **의미**: 병용은 일치하는 경우(위 시뮬레이션의 φ=0.5, 1.0)에 안정적이지만 경계에서는 불확실성을 드러내는 도구다. 판정이 갈리면 그림, 차분 전후 모형 비교, 시계열 교차검증을 함께 쓴다([시계열 교차검증 vs AIC](#time-series-cross-validation-vs-aic)).
- **실무 순서(해석)**: ① 그래프 ② ADF·KPSS 병용 ③ 충돌·부족이면 구조 변화 점검과 두 후보(d=0, d=1) 모형 비교.

## 그림으로 보기
```mermaid
flowchart TD
    A["ADF: 단위근 기각?"] --> C{"조합"}
    K["KPSS: 정상 기각?"] --> C
    C -->|"ADF 기각 + KPSS 미기각"| S["정상"]
    C -->|"ADF 미기각 + KPSS 기각"| U["단위근·차분"]
    C -->|"둘 다 기각"| X["충돌: 구조 변화 점검"]
    C -->|"둘 다 미기각"| I["증거 부족"]
```
```mermaid
flowchart LR
    P["φ가 1에 가까움"] --> D["일치율 하락"]
```

## 예시
```python
from statsmodels.tsa.stattools import adfuller, kpss
adf_p  = adfuller(y, regression="c", autolag="AIC")[1]
kpss_p = kpss(y, regression="c", nlags="auto")[1]
stationary = (adf_p < 0.05) and (kpss_p >= 0.05)
unit_root  = (adf_p >= 0.05) and (kpss_p < 0.05)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [ADF 검정](#adf-test) | H₀=단위근 |
| [KPSS 검정](#kpss-test) | H₀=정상 |
| 병용 | 두 결과를 조합해 해석 |
| [ndiffs](#ndiffs) | 한 검정으로 d를 자동 결정 |

## 더 읽을거리
- [statsmodels adfuller](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.adfuller.html) — ADF 귀무가설(열어 확인).
- [pmdarima.arima.ndiffs](https://alkaline-ml.com/pmdarima/modules/generated/pmdarima.arima.ndiffs.html) — KPSS·ADF·PP 선택(열어 확인).
