# Generalized ESD 검정

> 이상치가 **몇 개인지 정확히 모를 때**, 상한 r만 정해 두고 "가장 튀는 값을 하나씩 떼어 내며" 최대 r개까지 이상치를 찾는 검정(Rosner). 정규분포에 가까운 데이터를 전제로 한다.

## 쉽게 말하면
과일 상자에서 썩은 과일을 고를 때 "썩은 게 최대 10개쯤"이라고만 알고 있다고 하자. 가장 의심스러운 하나를 꺼내 보고, 다음으로 의심스러운 것을 또 꺼내 보며 10개까지 후보를 모은다. 그다음 "정말 이 정도로 튀는 게 우연이 아닌가?"를 단계마다 엄격한 잣대로 따져, 어디까지가 진짜 썩은 과일인지 정한다.

## 자세히
(NIST/SEMATECH e-Handbook의 Generalized ESD 절을 열어 확인, 구현·수치는 직접 실행)
- **가설**: H0 = 이상치 없음, Ha = 최대 r개 이상치 있음. Grubbs(정확히 1개)나 Tietjen-Moore(개수를 정확히 지정)와 달리 **상한만** 주면 된다.
- **통계량**: R_i = max|x − 평균| / s. 가장 먼 값을 하나 빼고 평균·표준편차를 다시 구해 r번 반복해 R₁…R_r을 얻는다.
- **임계값**: λ_i = (n−i)·t / √((n−i−1+t²)(n−i+1)), t는 자유도 n−i−1인 t 분포의 백분위수 p = 1 − α/(2(n−i+1)). 문서는 n ≥ 25면 근사가 매우 정확하고 n ≥ 15면 대체로 정확하다고 한다(Rosner 시뮬레이션).
- **판정**: R_i > λ_i인 **가장 큰 i**가 이상치 개수다. 중간에 R_i ≤ λ_i인 단계가 끼어 있어도 더 뒤에서 넘으면 거기까지 센다.
- **Grubbs 반복과의 차이**: 순차 Grubbs는 첫 단계에서 멈출 수 있어 이상치끼리 서로를 가리는 **마스킹**에 약하다. 문서 예시(Rosner 데이터 55개, α=0.05, r=10)에선 R₃=3.179 > λ₃=3.143이라 이상치 3개를 찾지만 첫 단계 R₁=3.118 < 3.158이라 순차 Grubbs는 0개로 끝난다.
- **직접 구현 확인**: N(10,1) 47개에 17, 18.5, −4를 더한 50개 데이터에서 r=6으로 돌리니 R₃=4.575 > λ₃=3.112로 **3개 검출**(−4, 18.5, 17). 구현은 NIST 식을 그대로 옮겼다.
- **주의**: 정규성 가정이 깨지면 오판한다. 문서도 예시 데이터에서 정규 확률도가 의심스럽다고 언급한다([이상치 전 정규성 점검](#normality-check-outliers)).

## 그림으로 보기
```mermaid
flowchart TD
    A["데이터 n개, 상한 r"] --> B["평균에서 가장 먼 값 R_i 계산"]
    B --> C["그 값을 제거"]
    C --> D{"r번 했나?"}
    D -- 아니오 --> B
    D -- 예 --> E["R_i와 λ_i 비교"]
    E --> F["R_i > λ_i인 가장 큰 i = 이상치 개수"]
```
```mermaid
flowchart LR
    G["Grubbs 1회"] --> G1["1개만 판단"]
    S["순차 Grubbs"] --> S1["마스킹에 약함"]
    E2["Generalized ESD"] --> E3["임계값을 개수에 맞게 보정"]
```

## 예시
```python
import numpy as np
from scipy import stats
def gesd(x, r, alpha=0.05):
    work, ids, n = np.array(x, float), np.arange(len(x)), len(x)
    R, L, rem = [], [], []
    for i in range(1, r + 1):
        m, s = work.mean(), work.std(ddof=1)
        j = np.argmax(abs(work - m)); R.append(abs(work[j] - m) / s)
        t = stats.t.ppf(1 - alpha / (2 * (n - i + 1)), n - i - 1)
        L.append((n - i) * t / np.sqrt((n - i - 1 + t * t) * (n - i + 1)))
        rem.append(ids[j]); work = np.delete(work, j); ids = np.delete(ids, j)
    k = max([i + 1 for i in range(r) if R[i] > L[i]], default=0)
    return k, rem[:k]
```
센서 로그 50개에서 "고장 신호가 최대 6개"라고만 알 때 쓴다. 반환된 k와 인덱스가 이상치다.

## 헷갈리는 것과 비교
| 검정 | 이상치 개수 | 특징 |
|---|---|---|
| Grubbs | 정확히 1개 | 단일 |
| Tietjen-Moore | 정확히 k개 지정 | 개수를 알아야 함 |
| Generalized ESD | 최대 r개 | 상한만 지정, 마스킹에 강함 |
| IQR 규칙 | 없음(규칙) | 가설검정 아님([IQR 규칙](#iqr-outlier-rule)) |

## 더 읽을거리
- [NIST Handbook — Generalized ESD Test](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h3.htm) — 식·판정·Rosner 예시(본문 확인).
