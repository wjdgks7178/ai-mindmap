# AUC 랭킹 지표

> ROC 곡선 아래 면적(AUC)은 "무작위로 뽑은 양성 항목이 무작위로 뽑은 음성 항목보다 점수가 높을 확률"로 해석되는 순위 품질 지표다. 0.5는 무작위, 1.0은 완벽하게 분리됨을 뜻한다.

## 쉽게 말하면
좋아한 영화 한 편과 안 본 영화 한 편을 무작위로 뽑아 모델 점수를 비교한다. 좋아한 영화의 점수가 더 높으면 정답이다. 이 쌍 비교를 수없이 반복해 정답 비율을 낸 것이 AUC다. BPR 같은 쌍별 순서 학습과 짝이 맞는 지표다.

## 자세히
(scikit-learn 모델 평가 문서와 직접 계산 기준)
- **ROC 곡선**: 판정 임계값을 바꿔 가며 참양성률(TPR)을 거짓양성률(FPR)에 대해 그린 곡선. `roc_curve(y, scores, pos_label=2)` 같이 쓰며 문서의 예(라벨 1,1,2,2, 점수 0.1,0.4,0.35,0.8)에서 fpr=[0, 0, 0.5, 0.5, 1], tpr=[0, 0.5, 0.5, 1, 1].
- **AUC(ROC-AUC)**: 곡선 아래 면적을 한 숫자로 요약. `roc_auc_score(y, y_score)`. 다중 클래스는 `multiclass='ovo'` 또는 `'ovr'`, `average`로 macro·weighted. `max_fpr`는 FPR이 일정 이하인 구간만 요약.
- **확률적 의미(해석)**: AUC = P(점수(양성) > 점수(음성)), 동점은 0.5로 계산. 문서의 발췌 구간에는 이 설명이 없어 일반 지식으로 적는다. **직접 확인**: 위 문서 예제의 `roc_auc_score`는 0.75이고, 양성-음성 4쌍 비교(동점 0.5)의 평균도 0.75로 같다.
- **추천에서의 사용(해석)**: 사용자별로 숨긴 양성 항목과 안 본 항목들의 점수를 비교해 평균한다([BPR](#bpr-ranking-loss) 실험에서 사용한 방식). 장점은 임계값이 필요 없다는 점, 한계는 **목록 상위의 품질을 따로 보지 못한다**는 점이다. 추천은 상위 10개가 중요하므로 [NDCG](#ranking-metrics-ndcg)·적중률@k를 함께 본다.
- 주의: 양성이 극히 적은 불균형 데이터에서 AUC는 낙관적일 수 있다(일반 지식). 중요 구간에는 `max_fpr`나 정밀도-재현율 곡선을 병행한다.

## 그림으로 보기
```mermaid
flowchart LR
    P["양성 항목 점수"] --> C["쌍 비교: 양성 > 음성?"]
    N["음성 항목 점수"] --> C
    C --> A["정답 비율 = AUC"]
```
```mermaid
flowchart TD
    V["AUC 값"] --> R05["0.5: 무작위"]
    V --> R1["1.0: 완벽 분리"]
```

## 예시
```python
from sklearn.metrics import roc_auc_score
roc_auc_score(y_true, scores)  # 사용자별로 계산 후 평균
```
추천 모델이 사용자 100명의 숨긴 항목에 대해 평균 AUC 0.91을 내고 인기 순위 기준선이 0.73이면 개인화 이득이 뚜렷하다(내 BPR 장난감 실험의 값과 같은 형태).

## 헷갈리는 것과 비교
| 지표 | 보는 것 |
|---|---|
| AUC | 전체 순위에서 양성>음성 확률 |
| [NDCG@k](#ranking-metrics-ndcg) | 상위 k의 위치 가중 |
| 정밀도·재현율 | 임계값에서의 분류 성능 |
| 적중률@k | 상위 k 안에 정답 유무 |

## 더 읽을거리
- [scikit-learn: Model evaluation (ROC)](https://scikit-learn.org/stable/modules/model_evaluation.html#roc-metrics) — roc_curve·roc_auc_score 사용법.
