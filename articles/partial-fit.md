# partial_fit과 점진 학습

> `partial_fit`은 scikit-learn에서 **데이터를 작은 묶음(미니배치)으로 나눠 한 묶음씩 모델에 이어서 학습시키는 메서드**다. 전체 데이터가 메모리에 안 들어가도 학습할 수 있게 해 주는 점진(incremental) 학습의 핵심이다.

## 쉽게 말하면
책 백 권을 한 번에 책상에 쌓을 수 없을 때, 한 권씩 읽고 노트에 점점 정리해 가는 방식이다. 읽은 책은 치워도 노트(모델 가중치)에는 내용이 남아 있다.

## 자세히
(scikit-learn "Strategies to scale computationally: bigger data"(v1.10.0 문서) 직접 확인, 2026-12-10.)
- **아웃오브코어 학습의 구성 3요소**: ① 인스턴스를 흘려보내는 **스트리밍**(파일·DB·네트워크) ② 인스턴스에서 특징을 뽑는 **특징 추출** ③ **점진 알고리즘**. `partial_fit` API를 구현한 추정기가 후보다. 모든 알고리즘이 점진 학습을 지원하는 것은 아니다.
- **어떤 추정기가 되나**(문서 목록): 분류 `MultinomialNB`, `BernoulliNB`, `Perceptron`, `SGDClassifier`, `MLPClassifier` / 회귀 `SGDRegressor`, `MLPRegressor` / 군집 `MiniBatchKMeans`, `Birch` / 분해·특징 `IncrementalPCA`, `MiniBatchNMF` 등 / 전처리 `StandardScaler`, `MinMaxScaler`, `MaxAbsScaler`.
- **필수 주의**: 분류에서 점진 학습기는 새 클래스를 처리하지 못할 수 있으므로 **첫 `partial_fit` 호출에 `classes=`로 가능한 모든 클래스를 넘긴다**.
- **특징 추출**: 학습 전에 어휘를 모를 때는 **해싱 트릭**(`HashingVectorizer`, `FeatureHasher`)처럼 상태가 없는 추출기를 쓴다(여러 번 훑을 수 있으면 상태 있는 벡터라이저도 가능).
- **알고리즘 성격**: Perceptron은 잘못 라벨링된 예에 오래 민감하고, SGD 계열은 더 강건하지만 학습률이 줄어들어 **뒤늦게 온 이질적 데이터**의 영향이 작다.
- **미니배치 크기**: 적합성과 메모리의 균형을 위해 튜닝이 필요하다. 문서 예제는 텍스트에서 벡터화가 학습보다 훨씬 비싸다는 것을 보여 준다.
- 한계: 한 번 지나간 데이터를 다시 못 보면 순서에 민감하다. 분포가 바뀌는 스트림에서는 [데이터 드리프트](#data-drift)에 주의한다.

## 그림으로 보기
```mermaid
flowchart LR
  S["데이터 스트림<br/>파일·DB"] --> B["미니배치"]
  B --> F["특징 추출<br/>HashingVectorizer"]
  F --> P["clf.partial_fit(X, y)"]
  P --> M["모델 갱신"]
  M --> B
```
```mermaid
sequenceDiagram
  participant D as 데이터 저장소
  participant C as SGDClassifier
  D->>C: 배치 1 + classes=[0,1]
  Note over C: 첫 호출에 전체 클래스 전달
  D->>C: 배치 2
  D->>C: 배치 3
  C-->>D: 학습 완료, 메모리에는 배치 하나만
```

## 예시
```python
from sklearn.linear_model import SGDClassifier
from sklearn.feature_extraction.text import HashingVectorizer
vec = HashingVectorizer(n_features=2**18)
clf = SGDClassifier()
for i, (texts, labels) in enumerate(read_batches("reviews.csv", 1000)):
    X = vec.transform(texts)
    clf.partial_fit(X, labels, classes=[0, 1] if i == 0 else None)
```
수백 GB 리뷰 파일을 1,000건씩 읽어 감성 분류기를 학습한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `fit` | 전체 데이터를 한 번에 학습, 이전 학습 내용 초기화 |
| `partial_fit` | 한 묶음씩 이어서 학습, 이전 내용 유지 |
| [온라인 학습](#online-learning) | 순차 도착 데이터로 갱신하는 개념, `partial_fit`은 구현 수단 |
| [아웃오브코어 학습](#out-of-core-learning) | 메모리 밖 데이터를 다루는 전략 전체 |

## 더 읽을거리
- [Strategies to scale computationally: bigger data (scikit-learn)](https://scikit-learn.org/stable/computing/scaling_strategies.html) — 추정기 목록·classes 주의, 직접 읽음.
