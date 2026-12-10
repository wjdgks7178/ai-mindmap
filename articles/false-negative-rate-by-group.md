# 집단별 미탐률

> 실제 양성인데 놓친 비율(**FNR=1−TPR**)을 집단별로 따로 보는 지표. 집단 간 격차가 크면 기회 균등이 깨진 것이다.

## 쉽게 말하면
시험에서 실제 합격할 사람 중 몇 %를 떨어뜨렸는지를 반별로 비교하는 것이다. 한 반만 유난히 많이 놓치고 있다면 문제다.

## 자세히
(Fairlearn 문서 직접 확인, 이 글의 정의는 문서와 FNR=1−TPR 관계에 근거한다.)
- Equal opportunity는 집단 간 TPR이 같아야 한다는 조건이며 동등하게 FNR도 같아야 한다. 문서는 FNR 동등을 직접 쓰지는 않는다.
- 중요한 영역(의료 선별·사기 탐지)에서는 놓침의 비용이 커서 FNR 격차가 핵심 지표다.
- 보고 요소: 집단별 FNR, 표본 수, 신뢰구간([집단 표본의 신뢰구간](#subgroup-sample-confidence-interval)).
- 기준이 되는 라벨 품질이 낮으면 FNR 해석도 흔들린다.

## 그림으로 보기
```mermaid
flowchart LR
  A["집단 A: 실제 양성"] --> A1["놓친 비율 FNR_A"]
  B["집단 B: 실제 양성"] --> B1["놓친 비율 FNR_B"]
  A1 --> G["격차 = |FNR_A − FNR_B|"]
  B1 --> G
```

## 예시
피부암 선별 AI에서 피부색 집단별 FNR을 비교해 한 집단만 높다면 재학습·데이터 보강.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FNR | 놓친 양성 비율 |
| FPR | 잘못 잡은 음성 비율 |

## 더 읽을거리
- [Fairlearn: Common fairness metrics](https://fairlearn.org/main/user_guide/assessment/common_fairness_metrics.html) — 직접 읽음.
