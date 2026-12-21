# TF-IDF 텍스트 특징

> 문서(상품 설명·기사)를 단어별 가중치 벡터로 바꾸는 방법. 한 문서에 자주 나오면서(TF) 다른 문서에는 드문(IDF) 단어일수록 큰 값을 준다.

## 쉽게 말하면
"그리고", "영화"처럼 어디에나 나오는 말은 어떤 영화를 설명하는 데 도움이 안 된다. "좀비", "우주선"처럼 이 영화에만 자주 나오는 말이 그 영화의 특징이다. TF-IDF는 흔한 말은 깎고 특이한 말은 키워서 설명문을 숫자로 요약한다.

## 자세히
(scikit-learn 공식 문서 기준)
- tf-idf(t,d) = tf(t,d) × idf(t). tf는 문서 d 안에서 단어 t의 빈도.
- scikit-learn 기본 idf(t) = log((1+n)/(1+df(t))) + 1 (n=문서 수, df=그 단어가 든 문서 수). 이어서 각 행을 **L2 정규화**한다. 기본값: `norm='l2', use_idf=True, smooth_idf=True, sublinear_tf=False`.
- 문서 예시: 문서 6개, 단어 3개 중 첫 단어는 모든 문서에 나오므로 idf=1(영향 최소). 둘째 단어는 1개 문서에만 나와 idf=2.25. 셋째는 2개 문서에서 idf≈1.84. 문서 1의 값은 [0.8515, 0, 0.5243].
- `TfidfVectorizer`는 `CountVectorizer`(단어 세기)와 `TfidfTransformer`를 합친 것이다. 존재 여부만 중요하면 `CountVectorizer(binary=True)`.
- 추천 활용(해석): 항목 설명문을 TF-IDF 벡터로 만들고 항목 간 [코사인 유사도](#cosine-vs-dot-product-vs-euclidean)를 구하면 "이 상품과 설명이 비슷한 상품"을 찾는 내용 기반 추천이 된다. 정규화되어 있어 내적=코사인이다.
- 한계: 단어 순서·의미를 모르고(동의어 "자동차"≠"차"), 어휘가 크면 벡터가 길다. 의미를 담으려면 [텍스트 임베딩](#text-embedding)을 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    T["설명문"] --> C["단어 세기 TF"]
    C --> I["흔한 단어 깎기 IDF"]
    I --> N["L2 정규화"]
    N --> V["TF-IDF 벡터"]
```
```mermaid
flowchart TD
    V1["항목 A 벡터"] --> S["코사인 유사도"]
    V2["항목 B 벡터"] --> S
    S --> R["비슷한 항목 추천"]
```

## 예시
```python
from sklearn.feature_extraction.text import TfidfVectorizer
vec = TfidfVectorizer()
X = vec.fit_transform(["우주선 전투 영화", "좀비 생존 영화", "우주선 탐사 다큐"])
```
첫째와 셋째 문서는 "우주선"을 공유해 유사도가 높고, "영화"는 흔해서 영향이 작다. (한국어는 형태소 분석을 거치면 더 낫다 — 해석.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 단어 수(Count) | 빈도만 |
| TF-IDF | 흔한 말 깎음 |
| [텍스트 임베딩](#text-embedding) | 의미를 담음, 학습 필요 |
| [범주형 인코딩](#categorical-feature-encoding-recsys) | 값 목록 → 열 |

## 더 읽을거리
- [scikit-learn: Feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html) — TF-IDF 식과 기본값, 예제.
