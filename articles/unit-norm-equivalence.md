# 정규화 시 동치 관계

> 벡터를 **길이 1(단위 벡터)** 로 정규화하면 내적·코사인·유클리드 거리가 **같은 순위**를 준다. 그래서 정규화 임베딩에서는 어떤 유사도를 쓰든 가장 가까운 항목의 순서가 같다.

## 쉽게 말하면
같은 길이의 줄 끝점들을 원 위에 놓고 "각도가 작을수록 가깝다"고 하면, 각도 순위는 직선 거리 순위와 같다. 길이가 제각각이면 이야기가 달라진다.

## 자세히
Google ML 문서(후보 생성 개요와 유사도 측정)를 직접 읽었다.
- **세 가지 측정**: 코사인(방향만, 길이 무관), 내적(= 코사인 × 두 벡터의 길이, 길이에 민감), 유클리드 거리(끝점 간 직선 거리, 작을수록 유사).
- **정규화하면 동치**: 문서는 벡터를 길이 1로 정규화하면 세 측정이 모두 코사인에 비례하므로 **동등한 순위**를 준다고 쓴다. 유클리드 거리는 정규화된 임베딩에서 내적의 **단조 함수**이며 ½‖q − x‖² = 1 − ⟨q, x⟩가 성립한다. 따라서 거리가 작을수록 내적이 크고, 순위가 같다.
- **정규화하지 않으면 다르다**: 내적은 **노름(길이)이 큰 항목**을 선호한다. 자주 보이는 인기 항목은 노름이 큰 경향이 있어 인기를 포착할 수 있지만 인기 항목이 결과를 지배할 수 있다. 드물게 보이는 항목은 갱신이 적어 초기화된 큰 노름을 유지할 수 있어 주의가 필요하다.
- **완화 변형**: ‖q‖^α‖x‖^α cos(q, x), 0<α<1로 노름 영향을 줄인다([임베딩 노름 점검](#embedding-norm-monitoring)).
- **실무 규칙**: ① 단위 벡터로 저장했다면 내적 인덱스를 써도 코사인 결과와 같다 ② 정규화하지 않은 임베딩에서는 인기 편향이 생길 수 있다 ③ 유사도 종류를 바꿀 때는 정규화 여부부터 확인.
- **한계**: 위 동치는 **정규화된 벡터**에 한정된다. 질의와 항목 중 한쪽만 정규화하면 일반적으로 성립하지 않는다(수식에서 따르는 사실이며 문서가 직접 쓰지는 않음).

## 그림으로 보기
```mermaid
flowchart LR
  U["단위 벡터"] --> D["내적 = cos θ"]
  U --> E["½‖q−x‖² = 1 − 내적"]
  U --> C["코사인 = cos θ"]
  D & E & C --> R["같은 순위"]
```

```mermaid
flowchart TB
  N["정규화 안 함"] --> P["내적이 노름 큰 항목 선호"]
  P --> B["인기 편향 가능"]
```

## 예시
```python
import numpy as np
q = q / np.linalg.norm(q); X = X / np.linalg.norm(X, axis=1, keepdims=True)
score_dot = X @ q
score_euc = -np.linalg.norm(X - q, axis=1)     # 같은 순서
```
(정규화 후에는 `argsort` 결과가 같다는 성질을 옮긴 예시이며 실행하지 않았다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 코사인 | 방향만 |
| 내적 | 방향 × 길이, 인기 편향 가능 |
| 유클리드 | 거리, 정규화 시 내적과 순위 동일 |
| [임베딩 노름 점검](#embedding-norm-monitoring) | 정규화하지 않을 때의 진단 |

## 더 읽을거리
- [Candidate generation overview (Google ML)](https://developers.google.com/machine-learning/recommendation/overview/candidate-generation) — 직접 읽음.
- [Measuring similarity from embeddings (Google ML)](https://developers.google.com/machine-learning/clustering/dnn-clustering/supervised-similarity) — 직접 읽음.
