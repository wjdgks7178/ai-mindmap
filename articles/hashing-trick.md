# 해싱 트릭

> 어휘 사전을 만들지 않고 **해시 함수로 특징(단어 등)을 곧바로 고정 크기 벡터의 열 번호에 대응**시키는 기법. 메모리가 작고 빠르며 처음 보는 단어도 처리하지만, 원래 특징을 되돌려 볼 수 없다.

## 쉽게 말하면
도서관 책을 "제목의 첫 글자"처럼 규칙 하나로 서가 번호에 즉시 배정하는 방식이다. 목록표를 따로 만들 필요가 없어 빠르지만, 서로 다른 책이 같은 칸에 들어갈 수 있고(충돌), 칸 번호만 보고 어떤 책인지 거꾸로 알기는 어렵다.

## 자세히
(scikit-learn 공식 문서 "Feature extraction — Feature hashing" 기준)
- **원리**: `FeatureHasher`는 각 특징에 해시 함수를 적용해 열 인덱스를 직접 얻는다. 학습 중 해시 테이블을 만들 필요가 없다. 문서의 표현대로 "속도와 메모리를 얻는 대신 검사 가능성(inspectability)을 잃는다 — 해셔는 입력 특징이 어떤 모양이었는지 기억하지 않고 `inverse_transform`이 없다."
- **도구**: `FeatureHasher`(딕셔너리·(특징, 값) 쌍·문자열 입력), `HashingVectorizer`(토큰화+카운트+해싱, 텍스트용). 출력은 항상 CSR 희소 행렬.
- **무상태**: `HashingVectorizer`는 `fit`이 필요 없고 `vocabulary_` 딕셔너리를 안 만들어, 큰 코퍼스에서 `CountVectorizer`가 겪는 메모리·피클링·병렬화 문제를 피한다.
- **기본 크기**: `n_features=2**20`(약 100만 열). 메모리가 걱정되면 `2**18`을 문서가 제안. **2의 거듭제곱**을 권한다(인덱스를 나머지로 정하기 때문).
- **충돌과 부호**: 서로 다른 특징이 같은 열로 가는 충돌이 생긴다. 기본값 `alternate_sign=True`는 해시의 부호 비트로 값의 부호를 정해 충돌이 서로 상쇄되게 한다(작은 테이블 `n_features<10000`에서 특히 유용). 큰 테이블이거나 음수를 못 받는 `MultinomialNB`·`chi2`를 쓰려면 `alternate_sign=False`. 문서의 장난감 예: `n_features=10`이면 0이 아닌 값 16개(충돌), 기본 크기면 19개(충돌 없음).
- **해시 함수**: 부호 있는 32비트 MurmurHash3, 최대 특징 수 2³¹−1(scipy.sparse 한계).
- **한계**: 역변환 불가, IDF 가중치 없음(상태가 필요하므로 — `make_pipeline(HashingVectorizer(), TfidfTransformer())`로 이어 붙임), 작은 `n_features`에서 충돌.
- **아웃오브코어 학습의 핵심**: 출력 차원이 고정이라 미니배치를 벡터화해 `partial_fit`에 먹이는 [아웃오브코어 학습](#out-of-core-learning)이 가능하다.

## 그림으로 보기
```mermaid
flowchart LR
    T["토큰: 'apple'"] --> H["해시 함수<br/>MurmurHash3"]
    H --> I["열 번호 = 해시 mod 2^20"]
    H --> S["부호 ±1"]
    I --> V["고정 크기 벡터에 값 더하기"]
    S --> V
```

## 예시
```python
from sklearn.feature_extraction.text import HashingVectorizer
vec = HashingVectorizer(n_features=2**18, alternate_sign=False)
X = vec.transform(["첫 문서", "두 번째 문서"])   # fit 불필요
```
수 GB 로그를 읽으며 매번 `vec.transform(batch)` 후 `partial_fit`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 해싱 트릭 | 사전 없이 해시로 열 지정, 충돌·역변환 불가 |
| CountVectorizer | 어휘 사전을 만들어 정확하지만 메모리 큼 |
| 임베딩 | 의미를 담은 학습된 벡터 |
| [partial_fit](#partial-fit) | 해싱 특징을 배치로 학습하는 짝 |

## 더 읽을거리
- [scikit-learn: Feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html) — 피처 해싱 절(열어서 읽음)
- [scikit-learn: Scaling strategies](https://scikit-learn.org/stable/computing/scaling_strategies.html) — 아웃오브코어와 해싱
