# average_precision_score

> scikit-learn에서 정밀도-재현율 곡선을 한 숫자로 요약하는 함수. 곡선 아래 면적을 "계단식 합"으로 계산한 평균 정밀도(AP)를 돌려준다.

## 쉽게 말하면
정밀도-재현율 곡선은 그림이라 비교하기 어렵다. 그림 아래 면적을 한 숫자로 줄여 "모델 A는 0.85, 모델 B는 0.62"처럼 말할 수 있게 한 것이다.

## 자세히
(scikit-learn `precision_recall_curve` 문서의 see-also와 위키백과 평가 지표 문서 기준)
- scikit-learn 문서는 정밀도-재현율 곡선의 요약 점수로 `average_precision_score`를 안내한다.
- 위키백과의 AveP 정의: 순위 k의 정밀도 P(k)에 관련도 rel(k)를 곱해 합하고 전체 정답 수로 나눈 값(곡선 아래 면적을 유한 합으로 근사). 검색되지 않은 정답은 정밀도 0으로 기여한다([평균 정밀도](#mean-average-precision)).
- **직접 계산**: 같은 점수 분포에서 양성 비율 50%일 때 0.853, 1%일 때 0.085(ROC-AUC는 각각 0.856, 0.833). 불균형일수록 AP가 AUC보다 훨씬 엄격하다([정밀도-재현율 곡선](#precision-recall-curve)).
- **주의(해석)**: AP의 기준선(무작위)은 양성 비율이다(양성 1%면 무작위 AP≈0.01). 그래서 AP 값을 양성 비율과 비교해서 읽어야 한다.

## 그림으로 보기
```mermaid
flowchart LR
    S["점수·라벨"] --> C["정밀도-재현율 곡선"]
    C --> A["계단식 합 = AP"]
```
```mermaid
flowchart TD
    B["기준선 = 양성 비율"] --> R["AP가 기준선보다 얼마나 높은가"]
```

## 예시
```python
from sklearn.metrics import average_precision_score
average_precision_score(y_true, y_score)
```

## 헷갈리는 것과 비교
| 지표 | 설명 |
|---|---|
| AP | PR 곡선의 요약 |
| [ROC-AUC](#auc-ranking-metric) | ROC 곡선의 요약 |
| [MAP](#mean-average-precision) | 질의 평균 AP |

## 더 읽을거리
- [scikit-learn: precision_recall_curve](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_curve.html) — see also에 average_precision_score.
- [Wikipedia: Evaluation measures (information retrieval)](https://en.wikipedia.org/wiki/Evaluation_measures_(information_retrieval)) — AveP 정의.
