# 보완 나이브 베이즈 (Complement NB)

> 한 클래스의 데이터가 아니라 "그 클래스가 아닌 모든 문서"의 통계로 가중치를 추정하는 나이브 베이즈 변형으로, 클래스 불균형이 있는 텍스트 분류에 강하다.

## 쉽게 말하면
"스팸의 특징"을 스팸 몇 통만 보고 배우면 표본이 적어 흔들린다. 대신 "스팸이 아닌 수만 통의 특징"을 잘 배워 두고, 새 메일이 그 "정상 메일"과 가장 안 닮았을수록 스팸이라고 판정하는 방식이다. 큰 쪽 데이터로 작은 쪽을 반대로 정의하는 셈이다.

## 자세히
- **MultinomialNB**(scikit-learn 가이드): 클래스 y의 단어 i 확률을 θ = (N_yi + α) / (N_y + α·n)으로 그 클래스 자기 샘플만으로 추정.
- **ComplementNB**: 클래스 c가 **아닌** 모든 문서의 단어 수로 θ를 추정하고, w = log θ를 정규화(w ← w / Σ|w|)한 뒤 분류 규칙 argmin_c Σ t_i·w_ci로 "보완 쪽과 가장 안 맞는" 클래스를 고른다. 가이드는 불균형 데이터에 특히 적합하고 텍스트 분류에서 MNB를 종종 상당한 차이로 앞선다고 소개한다. 2차 정규화는 긴 문서가 추정치를 지배하는 경향을 줄이기 위한 것이다.
- **원 논문**(Rennie, Shih, Teevan, Karger, ICML 2003): 나이브 베이즈가 빠르고 쉬워 기준선으로 쓰이지만 가정이 거칠어 성능이 낮다고 지적하며, 한 클래스의 학습 예제가 더 많을 때 결정 경계 가중치가 나빠지는 편향 같은 문제에 단순한 휴리스틱 해법을 제안한다. 수정된 알고리즘은 SVM 같은 최신 기법과 경쟁할 만하다고 주장한다.
- **스무딩**: α≥0, α=1은 Laplace, α<1은 Lidstone. 없으면 한 번도 안 나온 단어가 곱 전체를 0으로 만든다.
- 입력은 단어 횟수나 [TF-IDF](#tfidf-vectorizer-settings) 같은 횟수형 특징.

## 그림으로 보기
```mermaid
flowchart LR
    D["전체 문서"] --> S["클래스 c 문서 (적음)"]
    D --> K["클래스 c 아닌 문서 (많음)"]
    K --> W["보완 통계로 가중치 w_c 추정"]
    W --> P["가장 안 맞는 클래스 = 정답"]
```
```mermaid
flowchart TD
    M["MNB: 자기 클래스 샘플로 추정"] --> U["소수 클래스는 추정이 불안정"]
    C["CNB: 나머지 전체로 추정"] --> V["더 안정적"]
```

## 예시
```python
from sklearn.naive_bayes import ComplementNB
clf = ComplementNB(alpha=1.0).fit(X_train, y_train)  # X는 TF-IDF
```
문의 유형 중 "환불 분쟁"이 전체의 3%뿐일 때, MNB가 놓치던 소수 유형을 CNB로 개선하는지 검증 세트의 클래스별 재현율로 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MultinomialNB | 자기 클래스로 추정 |
| ComplementNB | 나머지 클래스로 추정, 불균형에 유리 |
| 로지스틱 회귀/SVM | 판별 모델, 더 느리지만 강한 경우 많음 |
| [텍스트 분류](#text-classification) | 이 알고리즘이 쓰이는 과제 |

## 더 읽을거리
- [scikit-learn 나이브 베이즈 가이드](https://scikit-learn.org/stable/modules/naive_bayes.html) — MNB·CNB 수식.
- [Tackling the Poor Assumptions of Naive Bayes Text Classifiers](https://people.csail.mit.edu/jrennie/papers/icml03-nb.pdf) — CNB 원 논문.
