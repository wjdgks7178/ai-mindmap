# 로지스틱 회귀

> 이름은 회귀지만 **분류 모델**이다. 입력의 선형 조합을 [시그모이드](#sigmoid-function)에 넣어 **클래스에 속할 확률(0~1)** 을 내고, 그 확률로 분류한다.

## 쉽게 말하면
점수표(가중합)로 점수를 매기고, 그 점수를 "합격 확률"로 환산하는 변환표(시그모이드)에 넣는다. 확률이 0.5 이상이면 합격으로 분류하는 식이다. 가중치가 어떤 특징이 확률을 올리고 내리는지 알려 줘 해석이 쉽다.

## 자세히
(scikit-learn 사용자 가이드 1.1.11 Logistic regression, 2026-12-16 확인. 읽은 문서는 최신 개발판으로 보이며 인자 이름이 버전마다 다를 수 있다.)
- 이진: p̂(x) = 1/(1+exp(−x·w)). 손실은 **로그 손실(교차 엔트로피)** 평균 + 정규화 항.
- 다중 클래스: 클래스마다 가중치 벡터를 두고 **softmax**로 확률을 만든다(K개 벡터, 대칭성 유지를 위해 의도적으로 K−1이 아님).
- 정규화: L1(희소 가중치), L2(기본, 큰 가중치 억제), Elastic-Net. 문서 본문은 정규화 강도를 `alpha`로 설명하고, 전통적으로 쓰이는 `C`는 대략 1/alpha(역수) 관계라고 안내 — 사용 버전의 API 문서를 확인할 것.
- 솔버: 기본 `lbfgs`(견고). 큰 데이터는 `saga`가 보통 더 빠르고, L1·Elastic-Net 다중 클래스에도 쓸 수 있다. `liblinear`는 One-vs-Rest 전용. 특징은 스케일링하는 것이 안전(특히 sag/saga).
- `LogisticRegressionCV`로 교차검증으로 정규화 강도를 고른다.
- 신경망과의 관계(일반): 은닉층 없는 가장 단순한 신경망 분류기 + 시그모이드/소프트맥스 출력과 같은 구조다.

## 그림으로 보기
```mermaid
flowchart LR
  X["특징 x"] --> W["선형 점수 w·x"]
  W --> S["시그모이드"]
  S --> P["확률 p"]
  P --> D{"p ≥ 0.5?"}
  D -->|"예"| Y["클래스 1"]
  D -->|"아니오"| N["클래스 0"]
```

## 예시
```python
from sklearn.linear_model import LogisticRegression
clf = LogisticRegression().fit(X, y)
clf.predict_proba(X[:3])
```
- 스팸 여부: 단어 빈도 특징 → 스팸 확률.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 선형 회귀 | 연속 값 예측 |
| 로지스틱 회귀 | 확률·분류 |
| softmax 회귀 | 다중 클래스 버전 |

## 더 읽을거리
- [scikit-learn: Logistic regression](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression) — 식·솔버·정규화.
