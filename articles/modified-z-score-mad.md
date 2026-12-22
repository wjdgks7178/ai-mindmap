# 수정 Z-점수와 MAD

> 평균·표준편차 대신 **중앙값과 MAD(중앙값 절대편차)** 로 계산한 견고한 이상치 점수. M = 0.6745·(x − 중앙값)/MAD, |M| > 3.5이면 이상치 후보로 표시한다.

## 쉽게 말하면
반 평균 키를 구할 때 키 2m인 농구부원이 섞이면 평균이 끌려 올라간다. 중앙값은 "한가운데 학생"이라 그 한 명에게 거의 흔들리지 않는다. 수정 Z-점수는 이 흔들리지 않는 기준으로 "얼마나 튀나"를 잰다.

## 자세히
(NIST/SEMATECH e-Handbook 기준, Iglewicz & Hoaglin 방식)
- **식**: M_i = 0.6745 (x_i − x̃) / MAD, MAD = median(|x_i − x̃|). |M_i| > 3.5이면 잠재적 이상치로 라벨링.
- **왜 필요한가**: 일반 [Z-점수](#z-score-anomaly)는 평균·표준편차가 이상치 자체에 영향을 받고, 표본이 작으면 Z의 최댓값이 표본 크기로 제한되어 이상치를 놓친다.
- **0.6745**: 정규분포에서 MAD를 표준편차 척도로 맞추는 상수(MAD ≈ 0.6745σ).
- **용도**: "라벨링"(조사할 후보 표시). 정식 판정에는 [Grubbs 검정](#grubbs-test) 등을 쓴다.
- 데이터가 대략 정규이거나 로그 변환 후 정규에 가까울 때 적합. 비정규 데이터는 먼저 히스토그램·확률도를 본다.

## 그림으로 보기
```mermaid
flowchart TD
    X["데이터"] --> M1["중앙값 계산"]
    M1 --> M2["|x − 중앙값| 의 중앙값 = MAD"]
    M2 --> S["M = 0.6745(x − 중앙값)/MAD"]
    S --> T{"|M| > 3.5 ?"}
    T -->|"예"| O["이상치 후보"]
    T -->|"아니오"| N["정상 범위"]
```
```mermaid
flowchart LR
    A["평균·표준편차"] -->|"이상치에 끌림"| B["Z-점수"]
    C["중앙값·MAD"] -->|"견고"| D["수정 Z-점수"]
```

## 예시
```python
import numpy as np
x = np.array([10, 11, 9, 10, 12, 10, 95])
med = np.median(x); mad = np.median(np.abs(x - med))
m = 0.6745 * (x - med) / mad
print(x[np.abs(m) > 3.5])   # [95]
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Z-점수 | 평균·표준편차 기반, 이상치에 취약 |
| 수정 Z-점수 | 중앙값·MAD 기반, 견고 |
| [Grubbs 검정](#grubbs-test) | 이상치 1개를 통계 검정 |
| [마스킹 효과](#masking-effect-outliers) | 이상치가 기준을 흐려 놓침 |

## 더 읽을거리
- [NIST Handbook 1.3.5.17 Detection of Outliers](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm) — 수정 Z-점수 식과 3.5 기준.
