# idf 평활

> idf 계산에서 **분자·분모에 1을 더해(1+n, 1+df)** 어떤 단어가 한 문서에도 없을 때 생기는 0 나눗셈을 피하는 보정. scikit-learn의 기본 설정(`smooth_idf=True`)이다.

## 쉽게 말하면
통계를 낼 때 "아직 아무도 쓴 적 없는 단어"가 나오면 0으로 나누게 된다. 그래서 모든 단어가 문서 전체에 "한 번씩은 등장하는 가상의 문서 하나"가 더 있다고 가정해 계산이 깨지지 않게 한다.

## 자세히
(scikit-learn 공식 문서 "Feature extraction — TF-IDF" 기준)
- **기본 TF-IDF**: tf-idf(t,d) = tf(t,d) × idf(t).
- **평활 idf**(기본 `smooth_idf=True`): `idf(t) = log((1 + n) / (1 + df(t))) + 1`. n은 전체 문서 수, df(t)는 단어 t가 등장한 문서 수.
- **비평활 idf**(`smooth_idf=False`): `idf(t) = log(n / df(t)) + 1`. df=0이면 0으로 나누게 된다.
- **직관**: 평활은 "모든 단어를 정확히 한 번씩 담은 가상의 문서 하나"를 말뭉치에 더한 것과 같다(문서의 설명). 그래서 학습 코퍼스에 없던 단어도 분모가 0이 되지 않는다.
- **끝에 더하는 +1**: 모든 문서에 나오는 단어의 idf가 0이 되어 완전히 무시되지 않도록 한다. 문서 예: 6개 문서에서 단어 1이 모두에 나오면 idf = ln(7/7) + 1 = 1. 단어 3이 2개 문서에 나오면 ln(7/3)+1 ≈ 1.8473. 그래서 `idf_`가 `[1.0, 2.25, 1.84]`.
- **L2 정규화**: 이후 각 행(문서 벡터)을 길이로 나눠 단위 벡터로(기본 `norm='l2'`). 첫 문서 원시 벡터 `[3, 0, 1.8473]`를 정규화하면 `[0.8515, 0, 0.5243]`.
- **교과서 정의와의 차이**: 위키피디아 정의는 로그(전체 문서 수 / 단어가 있는 문서 수)이며 모든 문서에 있는 단어는 0이 된다. 구현마다 평활·+1 여부가 다르므로 다른 라이브러리와 점수를 비교할 땐 공식을 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
    N["문서 수 n"] --> F["(1+n) / (1+df)"]
    D["단어가 등장한 문서 수 df"] --> F
    F --> L["log"]
    L --> P["+1"]
    P --> I["idf"]
```

## 예시
```python
from sklearn.feature_extraction.text import TfidfTransformer
counts = [[3,0,1],[2,0,0],[3,0,0],[4,0,0],[3,2,0],[3,0,2]]
t = TfidfTransformer()          # smooth_idf=True, norm='l2'
t.fit(counts)
print(t.idf_)                   # [1.   2.25 1.84]
```
평활이 없다면 어떤 단어가 한 문서에도 안 나오면 0 나눗셈 문제가 생긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 평활 idf | (1+n)/(1+df)로 0 나눗셈 방지 |
| 비평활 idf | n/df, 0 나눗셈 가능 |
| 마지막 +1 | idf 0을 피해 흔한 단어도 완전히 지우지 않음 |
| [tf 변형](#tf-variants) | 단어 빈도를 세는 방식의 선택 |

## 더 읽을거리
- [scikit-learn: TF-IDF term weighting](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting) — 평활 공식과 예제(열어서 읽음)
- [tf–idf — Wikipedia](https://en.wikipedia.org/wiki/Tf%E2%80%93idf) — 기본 정의(열어서 읽음)
