# 텍스트 분류 베이스라인

> 새 텍스트 분류 과제를 시작할 때 먼저 만들어 두는 빠르고 단순한 기준 모델(TF-IDF + 나이브 베이즈 또는 로지스틱 회귀). 이후 더 복잡한 모델은 이 기준을 넘어야 의미가 있다.

## 쉽게 말하면
새 식당을 열기 전에 "동네 평균 매출"부터 알아야 내 가게가 잘하는지 알 수 있다. 베이스라인은 그 동네 평균이다. 거대한 언어 모델을 붙이기 전에 몇 초 만에 만든 단순 모델이 몇 점인지 알아야 개선폭을 말할 수 있다.

## 자세히
(scikit-learn 예제 「Classification of text documents using sparse features」(20 newsgroups)를 읽고, 같은 설정을 직접 재현)
- **데이터(문서)**: 20 newsgroups 중 4개 범주(alt.atheism, talk.religion.misc, comp.graphics, sci.space). 학습 2,034개, 테스트 1,353개. 헤더·서명·인용문을 제거해(`remove=("headers","footers","quotes")`) 메타데이터로 맞히는 누수를 줄인다.
- **특징**: `TfidfVectorizer(sublinear_tf=True, max_df=0.5, min_df=5, stop_words="english")`를 학습 데이터로만 fit하고 테스트에는 transform만 한다. 특징 수는 5,316개.
- **문서의 비교 결과(정확도/학습 시간)**: Complement NB(alpha=0.1) 0.779 / 0.0025초, 로지스틱 회귀(C=5) 0.772 / 0.174초, SGD 0.764, Ridge 0.760, kNN 0.752, Linear SVC 0.752, NearestCentroid 0.748, 랜덤 포레스트 0.70 / 1.55초. 문서는 Complement NB가 정확도가 가장 높으면서 매우 빠르다고 정리하고, kNN의 느린 추론 시간은 차원의 저주 탓으로 본다.
- **직접 재현**: 같은 설정으로 다수 클래스만 찍으면 0.291(기준선의 바닥), ComplementNB 0.779, MultinomialNB(alpha=0.1) 0.772, alpha=1이면 0.757, 로지스틱 회귀 0.772(학습 1.4초, 내 환경). 문서와 같은 값이 나왔다. 평활화 α를 1에서 0.1로 바꾸니 0.015 올랐다.
- **의미(해석)**: 4개 범주에서 무작위 수준이 약 0.29이므로 0.78은 큰 개선이다. 하지만 사전학습 모델 기반 분류기가 더 높을 가능성이 크고, 그 가치는 이 기준선과 비교해서만 말할 수 있다.
- **주의**: 정확도 하나만 보지 않는다. 문서는 F1을 보고하지 않았다. 클래스 불균형이 있으면 F1·혼동 행렬을 함께 본다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
    T["텍스트"] --> V["TF-IDF 벡터화"] --> M["나이브 베이즈 / 로지스틱 회귀"] --> P["정확도 기준선"]
    P --> C["더 복잡한 모델과 비교"]
```

```mermaid
flowchart TB
    D["다수 클래스 찍기 0.29"] --> N["ComplementNB 0.78 · 2.5 ms"]
    N --> L["LogReg 0.77 · 수백 ms"]
    L --> R["랜덤 포레스트 0.70 · 1.6 s"]
```

## 예시
```python
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import ComplementNB
clf = make_pipeline(TfidfVectorizer(sublinear_tf=True, min_df=5, stop_words="english"), ComplementNB(alpha=0.1))
clf.fit(train_texts, train_labels); clf.score(test_texts, test_labels)
```
사내 문의 분류 프로젝트에서 LLM 도입 전에 이 파이프라인을 몇 분 만에 만들어 점수를 기록해 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [나이브 베이즈 분류기](#naive-bayes-classifier) | 베이스라인의 대표 모델 |
| [라플라스 평활화](#laplace-smoothing) | alpha를 1에서 0.1로 바꾸면 성능이 달라지는 이유 |
| 파인튜닝된 트랜스포머 | 보통 더 정확하지만 비용·시간이 크다. 그 가치는 베이스라인 대비 개선폭으로 판단 |

## 더 읽을거리
- [scikit-learn: Classification of text documents using sparse features](https://scikit-learn.org/stable/auto_examples/text/plot_document_classification_20newsgroups.html) — 8개 분류기 정확도·시간 비교
