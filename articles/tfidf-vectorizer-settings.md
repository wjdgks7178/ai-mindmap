# TF-IDF 벡터라이저 설정

> TF-IDF로 문서를 숫자 벡터로 바꿀 때 결과를 좌우하는 옵션들(n-gram 범위, min_df·max_df, sublinear_tf, 정규화, 불용어 등)과 scikit-learn 기본값.

## 쉽게 말하면
요리 레시피에서 "소금"은 모든 요리에 나오니 구별에 도움이 안 되고 "사프란"은 나오면 특징적이다. TF-IDF는 이 감각을 숫자로 만든다. 설정은 "어떤 재료를 무시할지, 두 단어 묶음도 재료로 볼지, 양을 어떻게 셀지"를 정하는 일이다.

## 자세히
(scikit-learn `TfidfVectorizer` 문서와 사용자 가이드 기준)
- **가중치**: tf-idf(t,d) = tf(t,d) × idf(t). 기본(`smooth_idf=True`) idf(t) = ln((1+n)/(1+df(t))) + 1. n은 문서 수, df는 그 단어가 든 문서 수. `smooth_idf=False`면 ln(n/df)+1.
- **주요 매개변수와 기본값**
  - `ngram_range=(1,1)`: (1,2)면 단어 하나+두 단어 묶음.
  - `min_df=1`, `max_df=1.0`: 너무 드물거나(미만) 너무 흔한(초과) 단어를 제외. 실수는 비율, 정수는 개수.
  - `sublinear_tf=False`: True면 tf 대신 1+log(tf)로 반복 효과를 누그러뜨림.
  - `norm='l2'`: 각 문서 벡터 길이를 1로.
  - `stop_words=None`, `max_features=None`, `lowercase=True`.
- **계산 예**(사용자 가이드): 문서 6개, 어떤 단어의 df=2면 idf=ln(7/3)+1≈1.8473, 원래 벡터 [3, 0, 1.8473]이 L2 정규화로 [0.8515, 0, 0.5243]. 모든 문서에 나오는 단어는 idf=1.
- **불용어 주의**: 내장 `'english'` 목록에는 알려진 문제가 있고, 과제에 따라 정보인 단어(예: computer)가 들어 있을 수 있다. 불용어 목록은 토크나이저가 만드는 형태와 맞아야 한다(기본 토크나이저는 "we've"를 "we"와 "ve"로 쪼개므로 "we've"만 넣으면 "ve"가 남는다). 한국어는 기본 토크나이저로 형태소가 나뉘지 않아 별도 토크나이저를 쓴다(일반적 주의).
- 문서는 파라미터를 교차 검증 격자 탐색으로 정하라고 권한다.

## 그림으로 보기
```mermaid
flowchart LR
    T["문서들"] --> C["토큰화·소문자·n-gram"]
    C --> F["min_df / max_df로 단어 걸러내기"]
    F --> W["tf × idf"]
    W --> N["L2 정규화"] --> X["희소 행렬 X"]
```
```mermaid
flowchart TD
    A["모든 문서에 나오는 단어"] --> L["idf = 1 (낮은 변별력)"]
    B["드문 단어"] --> H["idf 큼 (높은 변별력)"]
```

## 예시
```python
from sklearn.feature_extraction.text import TfidfVectorizer
vec = TfidfVectorizer(ngram_range=(1,2), min_df=2, max_df=0.9, sublinear_tf=True)
X = vec.fit_transform(corpus)
```
고객 불만 메일 분류에서 `min_df=2`로 오타성 단어를 걸러 내고 (1,2)-gram으로 "환불 불가" 같은 구를 잡는다. 값은 교차 검증으로 정한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CountVectorizer | 단어 횟수만 셈 |
| TfidfVectorizer | 횟수 × 희소성 가중, L2 정규화 |
| binary=True | 등장 여부만 (짧은 글에 유리할 수 있음) |
| [단어 임베딩](#word-embeddings-nlp) | 밀집 벡터, 의미 유사도 반영 |

## 더 읽을거리
- [TfidfVectorizer 문서](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html) — 매개변수 목록.
- [scikit-learn 텍스트 특징 추출 가이드](https://scikit-learn.org/stable/modules/feature_extraction.html) — idf 공식과 불용어 주의.
