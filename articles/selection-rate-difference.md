# 선택률 차이 계산

> 집단별 **선택률(양성으로 예측된 비율)**의 최댓값과 최솟값의 차이를 구해 인구통계적 동등성(demographic parity)을 점검하는 계산. 0이면 동등, 클수록 차이가 크다.

## 쉽게 말하면
대출 심사에서 A 집단은 60%가 승인되고 B 집단은 35%가 승인된다면, 두 비율의 차이 25%p가 "선택률 차이"다. 이 숫자가 0에 가까울수록 두 집단이 비슷한 비율로 통과한다는 뜻이다.

## 자세히
(Fairlearn 공식 문서 "Common fairness metrics" 기준)
- **정의**: 인구통계적 동등성은 예측이 민감 집단 소속과 **독립**이기를 요구한다. 이진 분류에서는 집단 간 **선택률이 같아야** 한다는 뜻이다.
- **`demographic_parity_difference()`**: 가장 높은 선택률과 가장 낮은 선택률의 **차이**. 0이면 동등. 문서의 샘플 데이터에서 **0.25**.
- **`demographic_parity_ratio()`**: 가장 낮은 선택률 ÷ 가장 높은 선택률. 1이면 동등. 같은 샘플에서 약 **0.667**([격차 영향 비율](#disparate-impact-ratio)).
- **계산 절차(일반)**: ① 집단별 예측 양성 수 ÷ 집단 크기로 선택률 ② 최대 − 최소.
- **기준 설정**: 문서는 허용 기준 수치를 정하지 않는다. 기준(예: 0.05 이내)은 도메인·법규·이해관계자 합의로 정한다(일반 설명).
- **한계(문서의 경고)**: 이 지표는 **예측값만** 쓰므로 정보를 버린다. 실제 정답 비율이 집단마다 다를 때 선택률이 같아야 하는지는 맥락의 문제다. 또한 집계 값이 세부 하위집단의 차이를 가릴 수 있다(심프슨의 역설). 교차 집단은 `MetricFrame`으로 더 세분해 본다.
- **함께 볼 지표**: [참양성률 동등](#true-positive-rate-parity)(정답이 있는 사람 중 맞게 선택된 비율), 거짓양성률, 정확도·재현율의 집단별 차이.

## 그림으로 보기
```mermaid
flowchart LR
    A["집단 A 선택률 60%"] --> D["차이 = 60% − 35% = 25%p"]
    B["집단 B 선택률 35%"] --> D
    D --> R["비율 = 35 / 60 ≈ 0.58"]
```

## 예시
```python
from fairlearn.metrics import demographic_parity_difference, demographic_parity_ratio
dpd = demographic_parity_difference(y_true, y_pred, sensitive_features=group)
dpr = demographic_parity_ratio(y_true, y_pred, sensitive_features=group)
```
(함수 이름과 방향은 위 Fairlearn 문서 기준. 서명·인자는 설치 버전의 문서로 확인.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 선택률 차이 | 최대−최소(0이 동등) |
| 선택률 비율 | 최소÷최대(1이 동등) |
| [격차 영향 비율](#disparate-impact-ratio) | 비율로 4/5 규칙 등을 해석 |
| [참양성률 동등](#true-positive-rate-parity) | 정답 라벨을 고려한 지표 |

## 더 읽을거리
- [Fairlearn: Common fairness metrics](https://fairlearn.org/main/user_guide/assessment/common_fairness_metrics.html) — 함수·샘플 값·경고(열어서 읽음)
