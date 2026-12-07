# 나이브 베이즈 분류기

> 베이즈 정리에 "특징들은 클래스가 주어지면 서로 독립"이라는 순진한(naive) 가정을 얹어, 클래스 사전확률에 특징별 가능도를 곱해 가장 큰 클래스를 고르는 분류기.

## 쉽게 말하면
스팸 메일을 가려내는 사서를 떠올려 보자. "무료", "당첨", "클릭" 같은 단어가 보일 때마다 "스팸일 가능성"에 점수를 더 얹는다. 단어끼리 서로 영향을 준다는 복잡한 관계는 무시하고, 각 단어를 독립된 증거로 취급한다. 가정은 틀려도 결과는 의외로 잘 맞는다.

## 자세히
(scikit-learn 문서 「Naive Bayes」를 읽고 정리)
- **분류 규칙**: `ŷ = argmax_y P(y) · Π_i P(x_i | y)`. 클래스 사전확률 `P(y)`는 학습 데이터에서의 비율이다.
- **변형**(`P(x_i|y)`을 어떻게 가정하느냐): Gaussian(연속값), Multinomial(단어 개수), Bernoulli(단어 유무, 없다는 사실도 증거로 쓴다), Complement(불균형 데이터), Categorical(범주형).
- **라플라스 평활화**: 학습에서 한 번도 못 본 단어가 나와 확률 0이 되면 곱 전체가 0이 된다. 개수에 α(=1이면 Laplace, 1 미만이면 Lidstone)를 더해 막는다.
- **장점**: 빠르고, 적은 데이터로도 되며, `partial_fit`으로 점진 학습이 된다.
- **약점**: 분류는 괜찮아도 확률 추정은 나쁘다. 문서는 `predict_proba` 값을 너무 믿지 말라고 한다.
- **예**: Iris 데이터 반반 분할에서 GaussianNB는 75개 중 4개를 틀렸다(문서 예제).
- **해석**: 신경망 이전의 텍스트 분류 기준선이었고, 지금도 빠른 베이스라인으로 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    Pr["사전 P(스팸)"] --> M["× P(무료|스팸) × P(당첨|스팸) × ..."]
    M --> C["클래스별 점수 비교"]
    C --> R["가장 큰 클래스 = 예측"]
```

```mermaid
flowchart TB
    Y["클래스 y"] --> X1["단어1"]
    Y --> X2["단어2"]
    Y --> X3["단어3"]
```

## 예시
- 스팸 필터: 메일 단어 개수 → MultinomialNB.
- 코드: `from sklearn.naive_bayes import GaussianNB; GaussianNB().fit(X_train, y_train).predict(X_test)`

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [베이즈 정리 입문](#bayes-theorem-intro) | 공식 자체. 나이브 베이즈는 이를 분류에 적용한 모델 |
| [사건의 독립](#independence-of-events) | 나이브 베이즈의 핵심 가정(조건부 독립) |
| 로지스틱 회귀 | 특징 간 상관을 가중치로 학습. 나이브 베이즈는 독립으로 가정 |

## 더 읽을거리
- [scikit-learn: Naive Bayes](https://scikit-learn.org/stable/modules/naive_bayes.html) — 변형·평활화·한계
