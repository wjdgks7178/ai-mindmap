# 특징 표준화

> 각 특징(열)에서 평균을 빼고 표준편차로 나눠 평균 0, 표준편차 1로 맞추는 전처리. z = (x − μ) / σ.

## 쉽게 말하면
키(cm)와 연봉(원)을 그대로 거리 계산에 넣으면 숫자가 훨씬 큰 연봉이 모든 걸 좌우한다. 둘 다 "평균에서 표준편차 몇 칸 떨어져 있나"로 바꿔 주면 같은 저울에 올라간다.

## 자세히
(scikit-learn 「Preprocessing data」의 Standardization 절을 읽고 정리)
- **공식**: 특징마다 평균을 빼고(centering) 표준편차로 나눈다(scaling). 목표는 평균 0, 분산 1.
- **왜 필요한가**: 문서는 선형 모델의 정규화(L1·L2)와 SVM의 RBF 커널처럼 "특징들이 0 근처, 비슷한 분산"을 가정하는 요소가 많다고 설명한다. 분산이 몇 자릿수 큰 특징이 목적 함수를 지배해 다른 특징을 학습하지 못하게 만들 수 있다. 경사하강법도 같은 이유로 수렴이 빨라지는 것이 일반적이다(이 부분은 문서가 직접 말하지 않은 내 해석).
- **누수 방지**: 평균·표준편차는 **학습 데이터에서만** 계산하고 같은 값을 테스트 데이터에 적용한다. `Pipeline`에 `StandardScaler`를 맨 앞에 넣으면 안전하다.
- **직접 확인한 계산**: 문서의 3×3 예제를 NumPy로 계산하니 열 평균 [1, 0, 0.333], 열 표준편차(모집단, ddof=0) [0.816, 0.816, 1.247]로 문서의 값(0.81, 0.81, 1.24)과 일치한다.
- **예외**: 희소 데이터는 평균을 빼면 0이 사라지므로 `with_mean=False`나 `MaxAbsScaler`. 이상치가 많으면 `RobustScaler`. 범위를 [0,1]로 만들고 싶으면 `MinMaxScaler`.
- **주의**: 트리 계열 모델은 보통 크기 조정이 필요 없다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
    R["원본 특징<br/>키 170, 연봉 5천만"] --> S["평균 빼기"] --> D["표준편차로 나누기"] --> Z["z점수<br/>0 근처의 비슷한 크기"]
```

```mermaid
flowchart TB
    T["학습 데이터"] -->|"μ, σ 계산"| F["scaler"]
    F --> T2["학습 데이터 변환"]
    F --> V["테스트 데이터 변환<br/>같은 μ, σ 사용"]
```

## 예시
```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
pipe = make_pipeline(StandardScaler(), LogisticRegression())
pipe.fit(X_train, y_train)
```
문서 예제는 이 파이프라인으로 테스트 점수 0.96을 얻었다(합성 데이터).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [표준편차](#standard-deviation) | 표준화에 쓰는 흩어짐의 척도 |
| 정규화(Min-Max) | 범위를 [0,1]로 맞춤. 분포 모양은 유지 |
| 배치 정규화 | 신경망 층 안에서 미니배치 단위로 수행 |

## 더 읽을거리
- [scikit-learn: Preprocessing data](https://scikit-learn.org/stable/modules/preprocessing.html) — StandardScaler와 대안, 누수 방지
