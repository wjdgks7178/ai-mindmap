# Fairlearn

> Fairlearn은 **AI 모델이 집단별로 얼마나 다르게 작동하는지 재고(평가), 그 불균형을 줄이는(완화) 알고리즘을 제공하는 오픈소스 파이썬 라이브러리**다. `MetricFrame`으로 집단별 지표를 쪼개 보는 것이 핵심이다.

## 쉽게 말하면
건강검진표를 성별·연령대별로 따로 뽑아 주는 도구다. 전체 평균은 괜찮아 보여도 특정 집단만 점수가 나쁘면 그 줄이 드러나고, 필요하면 보정 알고리즘을 적용해 차이를 줄인다.

## 자세히
(Fairlearn 문서 "Assessment"·"Mitigations"(0.16.0.dev0 문서) 직접 확인, 2026-12-10.)
- **평가(Assessment)**: ① **`MetricFrame`** — 정확도·거짓양성률 같은 어떤 지표든 **민감 속성 집단별로 분해**해 계산하고 집단 간 비교한다. 여러 민감 속성의 교차 집단, 통제 특성(control features), 부트스트랩 신뢰구간도 지원한다 ② 내부적으로 `MetricFrame`을 쓰는 **사전 정의 공정성 지표**(`demographic_parity_difference` 등)로 집계값을 바로 얻는다.
- **평가 절차**(문서): 피해 유형 식별 → 피해받을 수 있는 집단 식별 → 피해 정량화(분해 지표) → 집단 간 비교. 문서는 널리 쓰이는 지표를 "때로 무분별하게" 쓴다고 경고하며, **4/5 규칙(Four Fifths Rule)이 자주 오용된다**는 절을 따로 둔다.
- **완화(Mitigation) 알고리즘**: `ExponentiatedGradient`·`GridSearch`(공정 분류의 reductions 접근, 분류·회귀), `ThresholdOptimizer`(기존 분류기와 민감 속성을 받아 동등 기회 논문 방식의 **후처리**로 집단별 판정을 조정), `CorrelationRemover`(전처리: 민감 속성과 다른 특성의 상관을 선형 변환으로 제거), `AdversarialFairnessClassifier/Regressor`(적대적 학습: 신경망이 민감 속성을 추론하지 못하게 학습). 지원 공정성 정의: DP, EO, TPR 동등, FPR 동등 등.
- **문서의 핵심 경고**: 모든 알고리즘은 불공정 지표를 0에 가깝게 만드는 **수학적 보장**을 줄 뿐이며 **그것이 곧 공정함을 뜻하지는 않는다**.
- 과거에는 Fairlearn 대시보드(Jupyter 위젯)가 있었으나 현재 문서는 이를 과거 기능으로 설명한다.
- 시작: `pip install fairlearn`(일반 사용법).

## 그림으로 보기
```mermaid
flowchart LR
  D["평가 데이터<br/>정답·예측·민감 속성"] --> M["MetricFrame<br/>집단별 지표"]
  M --> G["집단 간 격차"]
  G --> Q{"허용 범위?"}
  Q -->|"예"| O["배포·모니터링"]
  Q -->|"아니오"| X["완화 알고리즘 적용"]
  X --> M
```
```mermaid
flowchart TD
  F["Fairlearn 완화"] --> P1["전처리: CorrelationRemover"]
  F --> P2["학습 중: ExponentiatedGradient·GridSearch·Adversarial"]
  F --> P3["후처리: ThresholdOptimizer"]
```

## 예시
```python
from fairlearn.metrics import MetricFrame
from sklearn.metrics import accuracy_score, recall_score
mf = MetricFrame(metrics={"acc": accuracy_score, "tpr": recall_score},
                 y_true=y, y_pred=pred, sensitive_features=gender)
print(mf.by_group)      # 집단별 표
print(mf.difference())  # 집단 간 최대 차이
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Fairlearn | 집단별 평가와 완화 알고리즘 |
| IBM AIF360 | 비슷한 목적의 다른 공정성 툴킷(일반 지식) |
| [공정성 지표](#fairness-metrics) | 지표 정의, Fairlearn이 계산해 줌 |
| [동등 기회](#equal-opportunity) | ThresholdOptimizer가 구현하는 후처리 기준 중 하나 |

## 더 읽을거리
- [Fairlearn: Assessment](https://fairlearn.org/main/user_guide/assessment/index.html) — MetricFrame·평가 절차, 직접 읽음.
- [Fairlearn: Mitigations](https://fairlearn.org/main/user_guide/mitigation/index.html) — 완화 알고리즘 표와 경고, 직접 읽음.
