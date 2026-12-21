# 정밀도-재현율 곡선

> 판정 임계값을 바꿔 가며 정밀도(내가 양성이라 한 것 중 진짜 양성 비율)와 재현율(진짜 양성 중 내가 찾아낸 비율)을 그린 곡선. 양성이 드문 불균형 데이터에서 ROC·AUC가 낙관적일 때 보완 지표로 쓴다.

## 쉽게 말하면
화재 경보기를 민감하게 하면 진짜 불은 다 잡지만(재현율↑) 오경보가 늘어(정밀도↓), 둔하게 하면 오경보는 줄지만 진짜 불을 놓친다. 이 균형을 임계값을 움직이며 한눈에 그린 것이 정밀도-재현율 곡선이다.

## 자세히
(scikit-learn `precision_recall_curve` 문서 기준 + 직접 계산)
- **정의**: 정밀도 = tp/(tp+fp) — 음성을 양성이라 하지 않는 능력. 재현율 = tp/(tp+fn) — 모든 양성을 찾는 능력.
- **함수**: `precision_recall_curve(y_true, y_score, *, pos_label=None, sample_weight=None, drop_intermediate=False)`. 이진 분류 전용. 반환 precision·recall은 길이 n_thresholds+1, thresholds는 증가 순서. **마지막 값은 precision=1, recall=0**(임계값 없음, 곡선이 y축에서 시작), **첫 값은 precision=양성 비율, recall=1**(항상 양성으로 예측하는 분류기).
- **문서 예시**: 라벨 [0,0,1,1], 점수 [0.1,0.4,0.35,0.8] → precision [0.5, 0.667, 0.5, 1, 1], recall [1, 1, 0.5, 0.5, 0], thresholds [0.1, 0.35, 0.4, 0.8]. 임계값 0.35에서 0.4(음성)·0.35(양성)·0.8(양성)이 양성으로 예측되어 정밀도 2/3, 재현율 1.
- **요약 점수**: `average_precision_score`(위치 가중 면적, [평균 정밀도](#mean-average-precision)).
- **직접 계산(불균형에서 AUC의 낙관)**: 같은 점수 분포(양성 N(1.5,1), 음성 N(0,1), 2만 개)에서 양성 비율 50%이면 ROC-AUC 0.856, 평균 정밀도 0.853으로 비슷하다. 양성 비율 1%이면 ROC-AUC는 0.833으로 거의 그대로인데 평균 정밀도는 **0.085**로 폭락한다. 양성이 드물면 소수의 오탐도 정밀도를 크게 깎기 때문이며 ROC-AUC만 보면 이 문제가 안 보인다.
- **쓰임(해석)**: 이상 탐지, 사기, 희귀 질환, 추천에서 희소한 클릭. [AUC](#auc-ranking-metric)와 병행.

## 그림으로 보기
```mermaid
flowchart LR
    T["임계값 낮춤"] --> RU["재현율 ↑"]
    T --> PD["정밀도 ↓(오탐 증가)"]
```
```mermaid
flowchart TD
    Q["양성이 드문가?"] --> Y["PR 곡선·평균 정밀도"]
    Q --> N["ROC-AUC로 충분"]
```

## 예시
```python
from sklearn.metrics import precision_recall_curve
p, r, th = precision_recall_curve(y_true, y_score)
```
경보 시스템에서 "재현율 90% 이상이면서 정밀도가 최대인 임계값"을 곡선에서 찾아 운영 임계값으로 정한다.

## 헷갈리는 것과 비교
| 곡선 | 축 | 불균형에서 |
|---|---|---|
| ROC | TPR vs FPR | 낙관적일 수 있음 |
| 정밀도-재현율 | 정밀도 vs 재현율 | 민감 |
| [부분 AUC](#max-fpr-partial-auc) | ROC 일부 | 낮은 FPR 구간 |

## 더 읽을거리
- [scikit-learn: precision_recall_curve](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_curve.html) — 정의, 반환값, 예시.
