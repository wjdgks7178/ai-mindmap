# ndiffs (필요한 차분 횟수 추정)

> 정상성 검정을 **차분 수준별로 반복**해 시계열을 정상으로 만드는 데 필요한 **차분 횟수 d**를 추정하는 함수. R의 `forecast::ndiffs`, 파이썬 pmdarima의 `ndiffs`가 대표적이며 `auto.arima`/`auto_arima`가 내부에서 쓴다.

## 쉽게 말하면
울퉁불퉁한 길을 평평하게 만들려고 롤러를 몇 번 굴려야 하는지 정하는 일이다. 한 번 굴리고 평평한지 재 보고, 아직 아니면 또 굴린다. 평평하다고 판정될 때까지 굴린 횟수가 d다. 다만 "평평하다"는 판정이 검정에 의존한다.

## 자세히
(pmdarima ndiffs 문서를 열어 확인, 판정 실험은 직접 실행)
- **정의(문서)**: 차분 수준마다 정상성 검정을 돌려, **여전히 정상으로 판정되는 가장 낮은 차분 수준**을 d로 반환한다. 상수 계열이면 0.
- **주요 인자**: `alpha`(기본 0.05, 유의수준), `test`(기본 'kpss', 'adf', 'pp' 선택), `max_d`(기본 2, 반환값 상한). `max_d`는 비계절 차분만 다루고 계절 차분은 `nsdiffs`를 쓴다.
- **직접 실험(길이 300, statsmodels의 KPSS·ADF를 이용한 간이 구현, 상수 포함)**:

| 시계열 | KPSS 기준 d | ADF 기준 d |
|---|---|---|
| 백색잡음 | 0 | 0 |
| AR(1) φ=0.5 | 0 | 0 |
| 랜덤워크 | 1 | 1 |
| I(2) (랜덤워크의 누적합) | 2 | 2 |

  구조가 분명하면 두 검정이 같은 답을 준다. ADF는 "단위근 있음"이 귀무가설이라 p>α이면 차분, KPSS는 "정상"이 귀무가설이라 p<α이면 차분한다.
- **주의(문서)**: ① 결과가 선택한 **검정과 α에 의존**한다 ② **휴리스틱**일 뿐 차분 후 정상성을 보장하지 않는다 ③ 계절 차분은 별도.
- **한계(해석)**: φ가 1에 매우 가까운 정상 과정은 검정력이 낮아 d를 과소·과대 추정할 수 있다([ADF 검정](#adf-test), [단위근 경계](#unit-root-boundary)). 과도한 차분은 분산을 키우고 MA 단위근을 만들 수 있어 필요 이상으로 하지 않는다.
- **쓰임**: `auto_arima`의 d 결정 단계, 전처리 자동화 파이프라인([pmdarima auto_arima](#pmdarima-auto-arima)).

## 그림으로 보기
```mermaid
flowchart TD
    S["시계열 y"] --> T0{"정상성 검정 통과?"}
    T0 -->|"예"| D0["d = 0"]
    T0 -->|"아니오"| X1["1차 차분"]
    X1 --> T1{"통과?"}
    T1 -->|"예"| D1["d = 1"]
    T1 -->|"아니오"| X2["2차 차분"]
    X2 --> D2["d = 2 (max_d)"]
```
```mermaid
flowchart LR
    K["KPSS: p<α → 차분"] --> N["ndiffs"]
    A["ADF: p>α → 차분"] --> N
```

## 예시
```python
from pmdarima.arima import ndiffs
d_kpss = ndiffs(y, alpha=0.05, test="kpss", max_d=2)
d_adf  = ndiffs(y, alpha=0.05, test="adf",  max_d=2)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ndiffs | 비계절 차분 횟수 추정 |
| nsdiffs | 계절 차분 횟수 추정 |
| [KPSS 검정](#kpss-test) | ndiffs가 쓰는 검정(귀무가설: 정상) |
| [ADF 검정](#adf-test) | ndiffs의 다른 선택지(귀무가설: 단위근) |

## 더 읽을거리
- [pmdarima.arima.ndiffs](https://alkaline-ml.com/pmdarima/modules/generated/pmdarima.arima.ndiffs.html) — 인자와 반환값(열어 확인).
