# 공정성 지표 정의

> 집단 간 공정성을 숫자로 재는 대표 지표: **인구통계 동등성(demographic parity)**, **균등화 오즈(equalized odds)**, **기회 균등(equal opportunity)**.

## 쉽게 말하면
장학금을 줄 때 "집단별 합격 비율을 맞추자(동등성)", "실력이 같은 사람끼리 합격 확률을 맞추자(오즈·기회)"는 서로 다른 공정성 정의다.

## 자세히
(Fairlearn 문서 직접 확인.)
- **Demographic parity**: 예측이 집단 소속과 독립. 집단별 선택률(긍정 예측 비율)이 같다. Fairlearn은 선택률의 **최대−최소 차이**(0이면 동등)와 **최소/최대 비율**(1이면 동등)로 잰다.
- **Equalized odds**: 참 라벨이 주어졌을 때 예측이 민감 속성과 독립. **TPR**(P(h=1|Y=1))과 **FPR**(P(h=1|Y=0))이 집단 간 같아야 한다. Fairlearn은 두 격차 중 큰 값을 돌려준다.
- **Equal opportunity**: 양성 클래스(Y=1)만 보는 완화형, TPR이 같아야 한다. FNR=1−TPR이므로 TPR 동일이면 FNR도 동일.
- 주의: demographic parity는 하위 집단으로 쪼개면 결과가 뒤집힐 수 있고(심프슨 역설), 작은 집단은 다중 비교 문제가 있다. 균등화 오즈·기회 균등은 **라벨이 현상을 제대로 측정한다는 전제**가 필요하다.
```python
from fairlearn.metrics import demographic_parity_difference, equalized_odds_difference
demographic_parity_difference(y_true, y_pred, sensitive_features=sf)
```
- 지표들은 동시에 만족할 수 없는 경우가 있어 목적에 맞는 것을 고른다(일반 원칙).

## 그림으로 보기
```mermaid
flowchart TD
  M["공정성 지표"] --> D["동등성: 선택률 같게"]
  M --> E["균등화 오즈: TPR·FPR 같게"]
  M --> O["기회 균등: TPR 같게"]
```

## 예시
채용 AI: 집단별 합격률 차이(동등성)와, 실제 적합자 중 합격 비율 차이(기회 균등)를 둘 다 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 동등성 | 결과 비율 동일 |
| 기회 균등 | 실제 양성의 TPR 동일 |
| 균등화 오즈 | TPR과 FPR 모두 동일 |

## 더 읽을거리
- [Fairlearn: Common fairness metrics](https://fairlearn.org/main/user_guide/assessment/common_fairness_metrics.html) — 직접 읽음.
