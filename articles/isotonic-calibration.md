# 등위 회귀 보정 (isotonic calibration)

> 모델 점수와 실제 확률의 관계를 **"점수가 오르면 확률도 오르거나 같다"는 조건(단조 증가)만 지키는 계단 함수**로 맞춰 보정하는 방법. 모양을 미리 정하지 않아 유연하지만 표본이 적으면 과적합한다.

## 쉽게 말하면
성적과 합격률을 연결하는 그래프를 그릴 때, S자 같은 모양을 정해 놓지 않고 **"점수가 높은데 합격률이 낮아지는 구간만 평평하게 눌러 펴는"** 방식이다. 결과는 계단처럼 보인다.

## 자세히
(scikit-learn *Probability calibration*, 직접 읽음)
- **목적식**: Σ(yᵢ − f̂ᵢ)²를 최소화하되 f̂가 점수 f에 대해 비감소. 해는 비모수 **계단 함수**이며 PAV(인접 위반 풀링) 알고리즘으로 구한다.
- **직접 푼 작은 예**: 점수 [0.1, 0.3, 0.4, 0.6, 0.7, 0.9], 실제 [0, 1, 0, 0, 1, 1]. 0.3~0.6 구간이 1,0,0으로 단조를 어기므로 평균 1/3로 풀링 → 보정 확률 [0, 0.33, 0.33, 0.33, 1, 1].
- **장점**: 어떤 단조 왜곡이든 교정 가능. 문서는 표본이 **약 1000개 이상**이면 시그모이드와 같거나 더 낫다는 연구를 인용.
- **위험**: 표본이 적으면 **과적합**. 또 같은 확률을 가진 구간이 생겨 **동점(tie)**이 늘고 순위가 바뀌어 AUC가 변할 수 있다(시그모이드는 보존).
- **사용**: `CalibratedClassifierCV(method="isotonic")`. 보정기는 분류기 학습 데이터와 분리된 데이터로 맞춘다. 다중 클래스는 클래스별 OvR 후 재정규화.
- 선택 요령(해석): 데이터가 충분하고 왜곡이 비대칭이면 isotonic, 데이터가 적으면 sigmoid나 온도 스케일링.

## 그림으로 보기
```mermaid
flowchart LR
    A["원래 점수-빈도 점들"] --> B["단조 위반 구간 발견"] --> C["인접 값을 평균으로 풀링"] --> D["계단형 보정 함수"]
```
```mermaid
flowchart TD
    Q{"표본 수"} -->|"약 1000 미만"| S["시그모이드 / 온도"]
    Q -->|"약 1000 이상"| I["isotonic도 후보"]
    I --> W["동점 증가 · AUC 변화 확인"]
```

## 예시
```python
from sklearn.calibration import CalibratedClassifierCV
cal = CalibratedClassifierCV(base_model, method="isotonic", cv=5).fit(X, y)
```
부실 위험 모델의 점수 구간(예: 0.4~0.6)에서 실제 부실률이 들쭉날쭉할 때, 단조 보정으로 "위험 점수 ↑ → 확률 ↑"를 보장한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [Platt 스케일링](#platt-scaling) | S자 형태 가정, 파라미터 2개 |
| [온도 스케일링](#temperature-scaling-calibration) | 다중 클래스용, 파라미터 1개 |
| [Brier 점수](#brier-score) | 보정 결과를 평가 |
| [ECE](#expected-calibration-error) | 구간별 오차 요약 |

## 더 읽을거리
- [Probability calibration (scikit-learn)](https://scikit-learn.org/stable/modules/calibration.html) — isotonic 정의와 비교(직접 읽음).
