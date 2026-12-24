# 사내 평가 세트

> 모델을 고를 때 **우리 데이터의 최근 구간으로 직접 만든 평가 세트**를 말한다. 공개 벤치마크는 학습 데이터와 겹칠 수 있어 믿기 어렵지만, 사내 데이터의 "모델이 학습한 뒤에 생긴 구간"은 가장 안전한 시험지가 된다.

## 쉽게 말하면
요리사를 뽑을 때 요리 대회 성적표(공개 벤치마크)를 보는 것도 좋지만, 우리 식당 메뉴로 직접 시험을 치르게 하는 편이 가장 확실하다. 이 시험은 요리사가 연습 때 본 적 없는 우리 식당의 최근 주문으로 내야 한다.

## 자세히
(scikit-learn `TimeSeriesSplit` 공식 문서를 열어 확인, 백테스트 수치는 직접 시뮬레이션)
- **왜 사내 세트인가**: 공개 벤치마크는 학습 코퍼스와 겹칠 수 있고([데이터셋 중복 감사](#dataset-overlap-audit), [벤치마크 누수](#benchmark-leakage-forecasting)), 도메인·빈도 분포가 내 업무와 다를 수 있다([도메인·빈도 커버리지](#domain-frequency-coverage)). 내 데이터를 쓰면 이 두 문제가 줄어든다. 단, 모델 학습 종료 시점을 알아야 그 이후 구간을 시험에 쓸 수 있다.
- **시간 순서로 나누기(sklearn 문서)**: `TimeSeriesSplit`은 k번째 분할에서 앞 k개 폴드를 학습, k+1번째 폴드를 시험으로 쓰며 "연속된 학습 세트는 이전 학습 세트의 상위 집합"이다. 일반 k-겹은 미래로 학습하고 과거로 평가할 수 있어 피한다. 매개변수: `n_splits`(기본 5), `test_size`, `max_train_size`(고정 길이 창), `gap`(학습 끝과 시험 사이에 비우는 표본 수).
- **gap의 쓰임(해석)**: 예측 지평만큼 `gap`을 두면 학습 구간 끝과 시험 구간 시작이 붙어 있을 때의 미세한 누수를 막는다. 문서 예에서 `gap=2`면 시험 직전 2개 표본이 학습에서 빠진다.
- **직접 시뮬레이션(여러 시점 백테스트)**: 월 주기 사인 + 추세 + 잡음 400점 시계열에서 시작점 200부터 12점씩 밀며 지평 12 예측을 16번 평가. 평균 절대오차(MAE): **Seasonal Naive 1.21, Naive 2.54, 평균값 7.43**. 시점별로 Seasonal Naive의 MAE는 표준편차 0.22로 흔들렸고(예: 0.92~1.36) 한 번만 평가하면 운에 따라 순위 해석이 달라질 수 있다. 그래서 **여러 시점**을 쓴다.
- **구성 요령(해석)**: ① 가장 최근 1~2 계절 주기를 시험 구간으로 ② 롤링 시작점을 여러 개 ③ 내 업무 지표(MASE·CRPS 등)와 기준선 포함([Scaled MAE](#scaled-mae), [CRPS](#crps)) ④ 모델별 설정을 시험 결과를 보고 고치지 않기(과적합) ⑤ 공개 벤치마크 순위는 참고만.

## 그림으로 보기
```mermaid
flowchart LR
    H["내 시계열(과거→최근)"] --> T1["학습 구간"]
    T1 --> G["gap(예측 지평만큼)"]
    G --> V["시험 구간(최근, 학습 종료 이후)"]
    V --> E["지표·기준선 비교"]
```
```mermaid
flowchart TD
    O1["origin 1"] --> S["평균 오차"]
    O2["origin 2"] --> S
    O3["origin k"] --> S
    S --> R["시점 변동 확인(표준편차)"]
```

## 예시
```python
from sklearn.model_selection import TimeSeriesSplit
tscv = TimeSeriesSplit(n_splits=5, test_size=12, gap=12)
for train_idx, test_idx in tscv.split(y):
    pred = forecaster.fit(y[train_idx]).predict(len(test_idx))
    # MASE·CRPS 등을 기준선(Seasonal Naive)과 함께 기록
```
파운데이션 모델은 학습이 없으니 `fit` 대신 문맥 윈도만 주고 예측한다(해석).

## 헷갈리는 것과 비교
| 개념 | 설명 |
|---|---|
| 공개 벤치마크 | 모델 간 일반 비교, 누수 가능 |
| 사내 평가 세트 | 내 업무 분포, 학습 종료 이후면 가장 안전 |
| 홀드아웃 | 한 번의 분할 |
| 롤링 시작점 | 여러 시점으로 반복 평가 |

## 더 읽을거리
- [scikit-learn TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) — 분할 방식·gap·예시(본문 확인).
