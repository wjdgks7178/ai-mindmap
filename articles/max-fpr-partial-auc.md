# 부분 AUC(max_fpr)

> ROC 곡선 전체가 아니라 거짓양성률(FPR)이 일정 값 이하인 왼쪽 구간만의 면적을 보는 AUC. 오경보가 많으면 안 되는 응용에서 쓴다.

## 쉽게 말하면
보안 경보에서 하루 오탐이 수천 건이면 아무도 안 본다. 이럴 때 "오탐률이 1% 이하로 억제되는 구간에서만 얼마나 잘 잡는가"만 평가하는 것이 부분 AUC다.

## 자세히
(scikit-learn 모델 평가 문서 기준 + 직접 계산)
- 문서: `roc_auc_score`의 `max_fpr`는 ROC 곡선을 **주어진 FPR까지만** 요약하는 옵션으로, 높은 FPR을 용납할 수 없는 응용을 위한 것이다.
- **직접 계산**(양성 100·음성 900, 양성 점수 ~N(1,1), 음성 ~N(0,1)): 전체 `roc_auc_score` = 0.760, `max_fpr=0.1`로 부분 AUC를 구하면 0.597. scikit-learn은 부분 AUC를 McClish 보정으로 0.5(무작위)~1(완벽) 범위로 맞춰 반환한다(일반 지식, 문서 발췌에는 없음). 전체 AUC가 0.76이어도 오탐 10% 이내 구간의 성능은 0.60으로 훨씬 낮다.
- **언제 쓰나(해석)**: 사기·침입 탐지, 의료 선별처럼 거짓양성 비용이 큰 경우, 추천에서 상위 소수만 노출되는 경우.
- 함께 볼 지표: 정밀도-재현율 곡선, [NDCG@k](#ranking-metrics-ndcg).

## 그림으로 보기
```mermaid
flowchart LR
    R["ROC 곡선 전체"] --> F["FPR ≤ max_fpr 구간만 자름"]
    F --> A["부분 면적 → 보정"]
```
```mermaid
flowchart TD
    Q["오탐 비용이 큰가?"] --> Y["부분 AUC·정밀도-재현율"]
    Q --> N["전체 AUC"]
```

## 예시
```python
roc_auc_score(y, scores, max_fpr=0.1)
```

## 헷갈리는 것과 비교
| 지표 | 설명 |
|---|---|
| [AUC](#auc-ranking-metric) | 곡선 전체 |
| 부분 AUC | 낮은 FPR 구간 |
| 정밀도@k | 상위 k의 정밀도 |

## 더 읽을거리
- [scikit-learn: Model evaluation (ROC)](https://scikit-learn.org/stable/modules/model_evaluation.html#roc-metrics) — `max_fpr` 옵션.
