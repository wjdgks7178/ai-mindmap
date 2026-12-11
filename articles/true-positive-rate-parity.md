# 참양성률 동등

> 실제로 양성인 사람들 중 **양성으로 맞게 예측된 비율(TPR, 재현율)**이 집단 간에 같도록 요구하는 공정성 기준. "자격 있는 사람은 집단과 무관하게 같은 확률로 인정받아야 한다"는 기회 동등(equal opportunity)의 구체 계산이다.

## 쉽게 말하면
대출을 갚을 능력이 실제로 있는 사람이 A 집단에서는 90%가 승인되고 B 집단에서는 70%만 승인된다면 B 집단의 능력자가 불리하다. 두 집단의 "능력자 승인율"을 같게 맞추자는 것이 TPR 동등이다.

## 자세히
(Fairlearn 공식 문서, Hardt·Price·Srebro 2016 초록 기준)
- **정의**: TPR = 실제 양성 중 양성으로 예측한 비율. **기회 동등(equal opportunity)**은 equalized odds의 완화판으로 **양성 라벨을 가진 기록만** 보고 집단 간 TPR이 같기를 요구한다. 거짓양성률(FPR) 격차는 고려하지 않는다(Fairlearn).
- **equalized odds와의 관계**: equalized odds는 TPR과 FPR이 모두 같아야 한다(더 엄격). `equalized_odds_difference()`는 TPR 격차와 FPR 격차 중 큰 쪽을 돌려준다.
- **계산**: 집단별로 `TP / (TP + FN)`을 구해 최댓값−최솟값(또는 비율)을 본다.
- **원 논문(Hardt 외, arXiv 1610.02413)**: 지도학습에서 보호 속성에 대한 차별을 다루는 기회 동등 기준을 제안. 기준은 **예측기, 목표 결과, 보호 속성의 결합 통계에만** 의존한다. 어떤 예측기든 이를 만족하게 사후 조정하는 방법을 보이고, 이 틀이 나쁜 분류의 비용을 불리한 집단에서 **의사결정자에게로** 옮겨 정확도 개선 유인을 준다고 주장한다. FICO 신용 점수 사례로 설명.
- **장점**: 인구통계적 동등성과 달리 **정답 라벨을 사용**하므로 집단별 실제 기저율이 달라도 이치에 맞는다. 자격 있는 사람의 기회에 초점을 둔다.
- **한계**: 라벨 자체가 편향될 수 있다(예: 과거 승인 결과를 정답으로 쓰면 과거의 차별을 학습). FPR 격차는 못 본다. 정답 라벨을 알 수 없는 상황(승인되지 않은 사람의 상환 여부)에서는 계산이 어렵다.

## 그림으로 보기
```mermaid
flowchart LR
    A["집단 A 실제 양성 100명"] --> A1["90명 승인<br/>TPR 0.90"]
    B["집단 B 실제 양성 100명"] --> B1["70명 승인<br/>TPR 0.70"]
    A1 --> G["TPR 격차 0.20"]
    B1 --> G
```

## 예시
```python
from fairlearn.metrics import true_positive_rate, MetricFrame
mf = MetricFrame(metrics=true_positive_rate, y_true=y_true, y_pred=y_pred, sensitive_features=group)
print(mf.by_group)   # 집단별 TPR
```
(지표 이름은 Fairlearn 버전별 문서에서 확인.) 대출 모델에서 상환 능력이 있는 지원자의 집단별 승인율을 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TPR 동등(기회 동등) | 실제 양성의 승인율 동등 |
| equalized odds | TPR+FPR 동등 |
| [인구통계적 동등성](#demographic-parity) | 라벨 무시, 선택률 동등 |
| [사후 임계값 조정](#post-processing-threshold) | TPR을 맞추는 구체적 방법 |

## 더 읽을거리
- [Equality of Opportunity in Supervised Learning (arXiv 1610.02413)](https://arxiv.org/abs/1610.02413) — 원 논문 초록(열어서 읽음)
- [Fairlearn: Common fairness metrics](https://fairlearn.org/main/user_guide/assessment/common_fairness_metrics.html) — equal opportunity 정의(열어서 읽음)
