# 아웃오브코어 학습

> 메모리(RAM)에 다 안 들어가는 데이터를 **작은 조각(미니배치)씩 읽어 들이며** 모델을 조금씩 갱신하는 학습 방식. "외부 메모리 학습"이라고도 한다.

## 쉽게 말하면
10톤 트럭분의 쌀을 한 번에 부엌에 들일 수 없을 때, 한 바가지씩 퍼 와서 밥을 짓는 것과 같다. 데이터 전체를 한꺼번에 올리지 않고 한 바가지(배치)를 읽고, 배우고, 버리고, 다음 바가지를 읽는다. 어느 순간에도 메모리에는 한 바가지만 있다.

## 자세히
scikit-learn 공식 문서(Computing with scikit-learn › Scaling strategies)는 세 부분으로 정리한다.
1. **스트리밍**: 파일·DB·네트워크에서 인스턴스를 조금씩 읽어 온다.
2. **특징 추출**: 어휘 사전을 미리 만들 수 없으니 상태가 없는(stateless) `HashingVectorizer`·`FeatureHasher`로 단어를 해시해 고정 크기 벡터로 바꾼다. 처음 보는 단어도 처리된다.
3. **증분 학습**: `partial_fit`을 지원하는 알고리즘에 배치를 하나씩 먹인다.
- 지원 추정기 예: 분류 `SGDClassifier`·`MultinomialNB`·`Perceptron`·`MLPClassifier`, 회귀 `SGDRegressor`, 군집 `MiniBatchKMeans`·`Birch`, 차원 축소 `IncrementalPCA`, 전처리 `StandardScaler` 등.
- **주의점**: 첫 `partial_fit`에 `classes=`로 가능한 모든 클래스를 알려야 한다. `SGD*`는 학습률이 줄어 뒤늦게 온 데이터의 영향이 작아진다. `Perceptron`은 오라벨에 민감하다. 문서에 따르면 특징 추출(벡터화) 비용이 학습 자체보다 훨씬 클 때가 많다.
- 딥러닝에서는 같은 아이디어가 `Dataset` 스트리밍(예: Hugging Face `datasets`의 streaming 모드, WebDataset)과 미니배치 SGD로 나타난다. 수 TB 코퍼스로 LLM을 학습하는 것도 사실상 아웃오브코어다.

## 그림으로 보기
```mermaid
flowchart LR
    D["디스크·DB·스트림<br/>(RAM보다 큼)"] -->|배치 읽기| H["해시 특징 추출"]
    H --> M["partial_fit<br/>모델 갱신"]
    M -->|배치 버림| D
    M --> O["최종 모델"]
```

## 예시
```python
from sklearn.feature_extraction.text import HashingVectorizer
from sklearn.linear_model import SGDClassifier
vec = HashingVectorizer(n_features=2**20)
clf = SGDClassifier()
for texts, y in stream_batches():          # 한 번에 수천 건만 읽음
    clf.partial_fit(vec.transform(texts), y, classes=[0, 1])
```
수십 GB 로그에서 스팸/정상 분류기를 노트북 8GB로 학습하는 장면.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [온라인 학습](#online-learning) | 데이터가 계속 도착하는 시간 흐름이 핵심. 아웃오브코어는 데이터가 "이미 있지만 큼" |
| [온라인 볼록 최적화와 후회](#online-convex-optimization) | 최악 보장을 증명하는 이론. 아웃오브코어는 공학적 기법 |
| 분산 학습 | 기계를 여러 대로 늘림. 아웃오브코어는 한 대로 버팀 |

## 더 읽을거리
- [scikit-learn: Strategies to scale computationally](https://scikit-learn.org/stable/computing/scaling_strategies.html) — 위 세 단계와 지원 추정기 목록
- [Online machine learning — Wikipedia](https://en.wikipedia.org/wiki/Online_machine_learning) — 아웃오브코어와 온라인 학습의 관계
