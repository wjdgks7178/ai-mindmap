# 시계열 훈련·시험 분리

> 시계열은 시간 순서를 지켜, 앞쪽을 훈련에, 가장 마지막 구간을 시험에 쓰는 분리 방식. 무작위로 섞으면 미래 정보가 훈련에 새어 들어 성능이 부풀려진다.

## 쉽게 말하면
어제까지의 일기로 내일을 예측하는 연습을 하는데, 시험 문제에 "모레 일기"가 섞여 있다면 점수는 의미가 없다. 시험은 항상 훈련보다 뒤의 날짜여야 한다.

## 자세히
(FPP3, scikit-learn `TimeSeriesSplit` 문서 기준)
- **기본 분리**: 훈련 세트로 파라미터를 추정하고, 모델이 한 번도 못 본 시험 세트로 정확도를 잰다. 시험은 보통 표본의 약 20%이며 **최장 예측 기간 이상**이어야 한다. 잔차는 적합도일 뿐 예측 오차가 아니다([기준선 먼저 원칙](#benchmark-first-principle)).
- **왜 섞으면 안 되나**: 일반 교차검증은 미래 관측으로 훈련하고 과거로 평가할 수 있어 정보가 누출된다. 시계열 분할은 시험 폴드를 항상 훈련 뒤에 둔다.
- **`TimeSeriesSplit`(sklearn)**: 기본은 데이터를 `n_splits + 1`개 블록으로 나눠, 첫 블록을 훈련으로 두고 분할마다 블록 하나씩 훈련에 더하며 다음 블록을 시험한다(확장 창). 훈련 세트는 이전 것의 상위 집합이다.
- **파라미터**: `n_splits`(기본 5, 최소 2), `test_size`(시험 크기 고정, 기본 n_samples // (n_splits+1)), `gap`(훈련 끝에서 시험 직전까지 버리는 표본 수 — 최근 관측으로 계산한 특징이 타깃에 영향을 줄 때 유용), `max_train_size`(지정하면 확장 창 대신 **슬라이딩 창**).
- **주의**: 표본은 시간순이고 간격이 같아야 하며 분할 전에 셔플하지 않는다. 그래야 폴드별 시험 기간 길이가 같아 지표를 비교할 수 있다([시계열 분할](#time-series-split)).

## 그림으로 보기
```mermaid
flowchart LR
    A["과거 ← 데이터 → 최근"] --> B["훈련: 앞 80%"]
    A --> C["시험: 마지막 20%"]
    B --> D["모델 학습"]
    D --> E["시험 구간 예측"]
    C --> F["실제값과 비교"]
    E --> F
```
```mermaid
flowchart TD
    F0["폴드0: 훈련 0 → 시험 1"] --> F1["폴드1: 훈련 0~1 → 시험 2"]
    F1 --> F2["폴드2: 훈련 0~2 → 시험 3"]
    F2 --> F3["gap을 두면 훈련 끝 몇 칸 제외"]
```

## 예시
```python
from sklearn.model_selection import TimeSeriesSplit
tscv = TimeSeriesSplit(n_splits=3, test_size=2, gap=2)
```
12개 표본이면 폴드0은 훈련 [0~3] → 시험 [6,7], 폴드1은 훈련 [0~5] → 시험 [8,9], 폴드2는 훈련 [0~7] → 시험 [10,11]이다(문서 예시).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 시계열 분리 | 시간 순서 유지, 시험이 뒤 |
| 무작위 분리 | 섞어서 분리, 시계열엔 부적합 |
| 확장 창 | 훈련이 점점 커짐 |
| 슬라이딩 창 | `max_train_size`로 오래된 데이터 버림 |

## 더 읽을거리
- [scikit-learn: TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) — 폴드 구성과 파라미터.
- [FPP3: Evaluating forecast accuracy](https://otexts.com/fpp3/accuracy.html) — 시험 세트 크기와 교차검증.
