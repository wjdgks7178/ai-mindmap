# MetricFrame

> Fairlearn의 객체로, 여러 성능 지표를 **민감 속성 집단별로 분해(disaggregate)해 계산**하고 전체값·집단 최솟값·최댓값·차이·비율을 한꺼번에 제공한다.

## 쉽게 말하면
반 전체 평균 점수만 보지 않고 "남학생 평균, 여학생 평균, 학년별 평균"을 한 표에 나란히 펼쳐 보여 주는 성적 분석표다. 평균에 가려진 차이를 바로 볼 수 있다.

## 자세히
(Fairlearn 공식 문서 "MetricFrame Overview" 기준)
- **생성**: 지표 이름 → 함수 사전(예: `recall_score`, `false_positive_rate`, `selection_rate`, `count`)과 `y_true`, `y_pred`, `sensitive_features`를 넘긴다. `demographic_parity_difference()` 같은 **미리 정의된 공정성 지표는 사전에 넣을 수 없다**(그 지표들은 내부적으로 MetricFrame을 쓴다).
- **`overall`**: 민감 특징을 무시하고 전체 데이터로 계산한 값. 문서 샘플: tpr 0.50, fpr 0.67, sel 0.56, count 18.
- **`by_group`**: 집단별 값. 문서 샘플 표:

| 집단 | tpr | fpr | sel | count |
|---|---|---|---|---|
| a | 0.5 | 1.00 | 0.75 | 4 |
| b | 0.6 | 0.00 | 0.50 | 6 |
| c | 0.4 | 0.67 | 0.50 | 8 |

- **`group_min()` / `group_max()`**: 지표별 집단 간 최솟값·최댓값(예: tpr 0.4~0.6).
- **`difference()`**: 기본은 최고와 최저 집단 사이의 **절대 격차**. `method='to_overall'`이면 각 집단을 전체 값과 비교.
- **`ratio()`**: 집단 간 비율로 1 이하로 유지. `to_overall` 방법도 있다. 비교에서는 **가장 큰 차이와 가장 작은 비율**이 반환된다.
- **분해 평가(disaggregated metrics)**: 성별 같은 슬라이스별로 지표를 계산해 오류율이 눈에 띄게 다른 집단을 찾는 접근. 이는 모델 성능 지표이며 인구통계적 동등성 같은 공정성 지표와는 구분된다.
- **더 쓰는 법(문서 목차)**: 교차 집단(여러 민감 특징, control features), 지표 함수에 추가 인자를 넘기는 고급 사용, 저장·불러오기, 시각화 섹션이 별도 페이지로 있다(이 노드에서는 열어 읽지 않음).
- **실무**: 모델 평가 파이프라인에 넣어 배포 전 집단별 격차를 자동 점검하고 보고서로 남긴다([공정성 기준 선택 기록](#fairness-choice-documentation)).

## 그림으로 보기
```mermaid
flowchart LR
    I["y_true · y_pred · sensitive_features"] --> M["MetricFrame<br/>metrics 사전"]
    M --> O["overall"]
    M --> G["by_group"]
    G --> D["difference()"]
    G --> R["ratio()"]
    G --> MM["group_min / group_max"]
```

## 예시
```python
from fairlearn.metrics import MetricFrame, selection_rate, false_positive_rate
from sklearn.metrics import recall_score
mf = MetricFrame(
    metrics={"tpr": recall_score, "fpr": false_positive_rate, "sel": selection_rate},
    y_true=y_true, y_pred=y_pred, sensitive_features=group)
print(mf.overall); print(mf.by_group); print(mf.difference())
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MetricFrame | 집단별 분해 계산 도구 |
| 공정성 지표 함수 | 격차를 하나의 값으로 요약(내부적으로 MetricFrame 사용) |
| 전체 지표 | 집단을 무시한 평균 |
| [선택률 차이](#selection-rate-difference) | MetricFrame으로도 계산 가능한 요약 값 |

## 더 읽을거리
- [Fairlearn: 공정성 평가(MetricFrame)](https://fairlearn.org/main/user_guide/assessment/perform_fairness_assessment.html) — 생성·속성·메서드(열어서 읽음)
- [Fairlearn: Assessment 개요](https://fairlearn.org/main/user_guide/assessment/index.html) — 하위 페이지 목차(열어서 읽음)
