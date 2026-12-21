# 범주형 특징 인코딩

> "장르=액션", "도시=런던" 같은 이름표 값을 모델이 계산할 수 있는 숫자 벡터로 바꾸는 방법. 가장 기본은 원핫(one-hot)과 멀티핫(multi-hot) 인코딩이다.

## 쉽게 말하면
체크박스 양식을 떠올리면 된다. 장르 칸에 액션·코미디·드라마가 있고, 이 영화는 액션과 코미디에 체크했다면 (1, 1, 0)이다. 숫자 1, 2, 3으로 번호를 붙이면 "코미디가 액션의 두 배"라는 엉뚱한 크기 관계가 생기니 칸을 따로 만든다.

## 자세히
(scikit-learn 공식 문서 기준)
- **원핫**: 범주 값 하나당 열 하나. 해당 값이면 1, 아니면 0. `DictVectorizer`는 문자열 속성을 이렇게 바꾸고 숫자 속성은 그대로 통과시킨다.
- **멀티핫**: 한 항목이 값을 여럿 가질 수 있으면(장르 여러 개) 각 값이 별도 열이 되어 여러 칸이 1이 된다. 영화의 장르·태그에 흔하다.
- 문서 예시: city가 Dubai/London/San Francisco이고 temperature가 숫자면 열은 `city=Dubai, city=London, city=San Francisco, temperature` 네 개이고, 첫 행은 [1, 0, 0, 33.0]이 된다.
- 결과는 기본적으로 **희소 행렬(scipy.sparse)** 이다. 값이 대부분 0이라 열이 아주 많아도 메모리가 관리된다.
- `fit` 때 보지 못한 값은 `transform`에서 무시된다. 새 장르가 나오면 새 열이 생기지 않으니 주의.
- 한계(해석): 값이 수만 개(예: 상품 ID)면 열이 폭발한다. 이때는 해시 트릭이나 **학습된 임베딩**으로 넘어간다([임베딩 개념](#text-embedding)).

## 그림으로 보기
```mermaid
flowchart LR
    G["장르: 액션, 코미디"] --> V["열: 액션 코미디 드라마"]
    V --> O["벡터 1 1 0"]
```
```mermaid
flowchart TD
    A["범주 값 개수"] --> B{"적은가?"}
    B -->|"예"| C["원핫·멀티핫"]
    B -->|"아니오"| D["임베딩·해싱"]
```

## 예시
```python
from sklearn.feature_extraction import DictVectorizer
vec = DictVectorizer()
X = vec.fit_transform([{"genre=action":1,"genre=comedy":1,"year":2020}])
```
영화 메타데이터를 이렇게 벡터로 만들어 두면 항목 간 코사인 유사도를 구해 내용 기반 추천에 쓸 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 라벨 인코딩 | 값에 정수 번호. 순서·크기가 생긴 것처럼 보임 |
| 원핫 | 값마다 열, 한 칸만 1 |
| 멀티핫 | 여러 칸이 1 |
| [TF-IDF](#text-feature-tfidf-recsys) | 단어 가중치를 담은 텍스트 벡터 |

## 더 읽을거리
- [scikit-learn: Feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html) — DictVectorizer와 희소 출력.
