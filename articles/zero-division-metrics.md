# 0으로 나눔 처리

> 정밀도는 "양성으로 예측한 게 하나도 없으면", 재현율은 "실제 양성이 하나도 없으면" 분모가 0이 되어 **정의되지 않는다.** scikit-learn은 기본으로 0을 돌려주며 경고를 내고, `zero_division`으로 이 처리를 바꾼다.

## 쉽게 말하면
"적중률"을 "맞힌 수 ÷ 쏜 수"로 정의했는데 한 발도 안 쐈다면 0÷0이다. 0점인지, 만점인지, 계산 불가인지 정하지 않으면 평균이 왜곡된다.

## 자세히
(출처: scikit-learn 문서 `precision_recall_fscore_support`의 Notes·`zero_division` 설명을 열어 확인하고, scikit-learn 1.9.1에서 동작을 직접 실행해 확인, 2026-12-04.)
- **언제 정의되지 않나(문서)**: TP+FP = 0이면 정밀도가 정의되지 않고(해당 클래스를 예측한 표본이 없음), TP+FN = 0이면 재현율이 정의되지 않으며(해당 클래스의 실제 표본이 없음), TP+FN+FP = 0이면 F-점수가 정의되지 않는다.
- **기본 동작(문서)**: 지표를 **0으로 두고 `UndefinedMetricWarning`**을 낸다. `zero_division`으로 바꿀 수 있다.
- **`zero_division` 값(문서)**: `"warn"`(기본, 0처럼 동작하되 경고), `0.0`, `1.0`, `np.nan`. `np.nan`이면 그 값은 **평균에서 제외**된다(1.3에서 추가).
- **직접 실행(1.9.1)**: `precision_score([0,0,1,1],[0,0,0,0])`은 0.0과 `UndefinedMetricWarning`. `zero_division=1.0`이면 1.0, `np.nan`이면 nan. 실제 양성이 없는 입력의 `recall_score`는 기본이 0.0(경고), `np.nan`이면 nan.
- **의미 있는 선택(해석)**: 예측이 하나도 없는 모델이 정밀도 1.0을 받으면 과대평가라 0이 보수적이다. 반대로 "문제가 없는 데이터에서 놓친 게 없다"는 재현율 1.0이 자연스러운 경우도 있다. **평균에 섞이는 값이 달라져** macro 점수가 크게 바뀔 수 있으니, 비교할 때는 같은 설정을 쓰고 몇 클래스가 정의되지 않았는지 함께 본다.

## 그림으로 보기
```mermaid
flowchart TD
  P["TP+FP = 0 ?"] -->|"예"| U["정밀도 정의 불가"]
  U --> Z{"zero_division"}
  Z -->|"warn 기본"| W["0 + 경고"]
  Z -->|"0.0 / 1.0"| V["그 값으로 대체"]
  Z -->|"np.nan"| N["평균에서 제외"]
```
```mermaid
flowchart LR
  A["클래스 A 정밀도 0.8"] --> M["macro 평균"]
  B["클래스 B 정의 불가"] -->|"0으로 처리"| M
  B -->|"nan 제외"| M2["B를 뺀 평균"]
```

## 예시
```python
from sklearn.metrics import precision_score
import numpy as np
precision_score([0,0,1,1],[0,0,0,0])                      # 0.0 + 경고
precision_score([0,0,1,1],[0,0,0,0], zero_division=np.nan) # nan
```
- 사기 탐지 모델이 한 건도 사기로 예측하지 않은 주간의 정밀도 보고서를 어떻게 처리할지 정해 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| zero_division=0 | 정의 불가를 0점 처리 |
| zero_division=1 | 정의 불가를 만점 처리 |
| zero_division=nan | 평균에서 제외 |
| [micro·macro·weighted 평균](#averaging-micro-macro) | 정의 불가 값이 평균에 영향 |

## 더 읽을거리
- [precision_recall_fscore_support (scikit-learn)](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html) — 정의 불가 조건과 zero_division(열어 확인, 직접 실행).
