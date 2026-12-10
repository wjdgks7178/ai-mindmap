# 인구통계적 동등성

> 인구통계적 동등성(demographic parity)은 **모델의 예측이 민감 속성(성별·인종 등)과 통계적으로 독립이어야 한다**는 공정성 기준이다. 이진 분류에서는 **집단별 선택(승인)률이 같다**는 뜻이다.

## 쉽게 말하면
이력서 선별 모델이 남성 지원자의 40%를 면접에 올린다면 여성 지원자도 40%를 올려야 한다는 기준이다. 지원자의 실제 실력은 따지지 않고 "결과 비율"만 맞춘다.

## 자세히
(Fairlearn 사용자 가이드 "Common fairness metrics" 직접 확인, 2026-12-10.)
- **정의**: 분류기 h가 분포 (X, A, Y) 아래에서 예측 h(X)가 민감 속성 A와 독립이면 만족. 이는 `E[h(X) | A=a] = E[h(X)]`와 동치(Agarwal 등). 회귀에서는 예측값이 A와 독립이거나 집단별 평균 예측값을 비교한다.
- **다른 이름**: 독립성(independence), 집단 공정성(group fairness), 통계적 동등성(statistical parity), 격차 영향(disparate impact).
- **무엇을 잡아내나**: 기회·자원·정보를 집단에 다르게 배분하는 **배분 피해(allocation harm)**. 예: 자격과 무관하게 남성 이력서를 더 많이 통과시키는 채용 AI. 구현이 가장 쉬운 지표다.
- **가정(문서가 명시)**: 이 지표를 공정성으로 삼는 것은 ① 데이터가 현실을 잘못 반영하거나(예: 조직의 남성 편향) ② 데이터는 정확하지만 현상 자체가 부당하다(예: 과잉 단속 때문에 높게 나온 범죄율)는 가정 위에 서 있다. 둘 다 아니면 의미 있는 측정이 아닐 수 있다.
- **한계**: 정답 라벨을 보지 않아, 실제 자격 분포가 집단별로 다르면 맞추는 과정에서 자격 있는 사람을 놓치거나 무작위 선택으로 숫자만 맞추는 일이 생길 수 있다. 학습의 최적화 제약으로 쓰기에도 다른 중요 변수에 대한 예측 분포를 요구하지 않아 적합하지 않을 수 있다.
- **Fairlearn API**: `demographic_parity_difference()`(집단별 선택률의 최대−최소, 0이면 동등)는 분류 전용이다. 더 엄격한 [균등 오즈](#fairness-metrics)는 라벨을 반영한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["집단 A 지원자 1000명"] --> SA["선택 400명<br/>선택률 40%"]
  B["집단 B 지원자 1000명"] --> SB["선택 300명<br/>선택률 30%"]
  SA --> D["차이 0.10<br/>동등성 위반"]
  SB --> D
```
```mermaid
flowchart TD
  P["인구통계적 동등성"] --> Y["보는 것: 결과 비율"]
  P --> N["안 보는 것: 정답 라벨, 실제 자격"]
```

## 예시
```python
from fairlearn.metrics import demographic_parity_difference
diff = demographic_parity_difference(y_true, y_pred, sensitive_features=gender)
# 0에 가까울수록 선택률 차이가 작다
```
채용 모델 배포 전 점검표에 "선택률 차이 0.05 이내"를 넣되, 법적·윤리적 맥락과 함께 해석한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 인구통계적 동등성 | 선택률이 집단 간 같음(라벨 무시) |
| [동등 기회](#equal-opportunity) | 자격 있는 사람의 TPR이 같음 |
| [공정성 지표 전체](#fairness-metrics) | 지표들의 모음과 충돌 관계 |
| [공정성 불가능성](#fairness-impossibility) | 여러 기준을 동시에 만족하기 어려움 |

## 더 읽을거리
- [Common fairness metrics (Fairlearn)](https://fairlearn.org/main/user_guide/assessment/common_fairness_metrics.html) — 정의·가정·한계, 직접 읽음.
