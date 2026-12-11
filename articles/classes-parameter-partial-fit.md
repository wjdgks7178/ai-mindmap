# 첫 호출의 classes 인자

> 점진 학습기의 `partial_fit`을 **처음 부를 때 가능한 모든 클래스(라벨)를 `classes=`로 미리 알려 주어야** 한다는 규칙. 이후 호출에서는 생략할 수 있다.

## 쉽게 말하면
시험 채점표를 첫날 미리 받는 것과 같다. 매일 문제 일부만 풀면서 채점표에 있는 모든 보기(클래스)를 알아야 나중에 처음 보는 보기가 나와도 칸이 있다. 채점표 없이 시작하면 나중에 새 보기가 나왔을 때 자리가 없다.

## 자세히
(scikit-learn `SGDClassifier.partial_fit` 문서 기준)
- **정의**: `classes`는 shape `(n_classes,)`의 배열로, **모든 `partial_fit` 호출에 걸쳐 나타날 클래스 전체**의 목록이다. 전체 데이터의 타깃 벡터에서 `np.unique(y_all)`로 얻을 수 있다.
- **규칙**: **첫 호출에서는 필수**, 이후 호출에서는 **생략 가능**. 각 호출의 `y`가 `classes`의 모든 라벨을 담을 필요는 없다(그 배치에 없는 라벨도 괜찮다).
- **왜 필요한가**: 점진 학습은 데이터를 한 번에 보지 못하므로 출력 층의 크기(클래스 수)를 처음에 정해야 한다. 한 배치에 일부 클래스만 있어도 전체 클래스를 알게 해 준다.
- **미등록 라벨의 동작**: `y`에 `classes`에 없는 라벨이 있을 때의 동작은 문서에 적혀 있지 않다(오류가 날 것으로 예상되지만 직접 확인할 것). 안전한 습관은 첫 호출에 **전체 라벨 집합**을 주는 것이다.
- **한 번에 한 에폭**: `partial_fit`은 내부적으로 `max_iter=1`이라 한 번의 에폭만 수행한다. 수렴·조기 종료·학습률 조정은 사용자 몫이다.
- **손실 선택(참고)**: `SGDClassifier` 기본 손실 `hinge`(선형 SVM), `log_loss`(로지스틱 회귀), `modified_huber` 등. `predict_proba`는 `log_loss`와 `modified_huber`에서만 가능.
- **실무 팁**: 스트리밍에서 클래스가 나중에 늘어날 수 있다면 여유 라벨 집합을 처음에 정의하거나, 새 클래스가 생길 때 모델을 새로 만드는 정책을 정한다. [아웃오브코어 학습](#out-of-core-learning)과 [해싱 트릭](#hashing-trick)과 함께 쓰는 표준 패턴.

## 그림으로 보기
```mermaid
sequenceDiagram
    participant D as 데이터 스트림
    participant M as SGDClassifier
    D->>M: 배치1 + classes=[0,1,2] (필수)
    D->>M: 배치2 (classes 생략)
    D->>M: 배치3 (라벨 0만 있어도 OK)
```

## 예시
```python
import numpy as np
from sklearn.linear_model import SGDClassifier
clf = SGDClassifier(loss="log_loss")
classes = np.unique(y_all)              # 전체 라벨 집합
clf.partial_fit(Xb1, yb1, classes=classes)   # 첫 호출: 필수
clf.partial_fit(Xb2, yb2)                    # 이후: 생략 가능
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| classes 인자 | 전체 라벨 집합 선언 |
| 배치의 y | 그 배치에 실제로 나타난 라벨 |
| [partial_fit](#partial-fit) | 이어서 학습하는 메서드 |
| fit | 한 번에 처음부터 학습(에폭 반복) |

## 더 읽을거리
- [SGDClassifier 문서](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.SGDClassifier.html) — partial_fit과 classes(열어서 읽음)
- [scikit-learn: Scaling strategies](https://scikit-learn.org/stable/computing/scaling_strategies.html) — 아웃오브코어 주의점
