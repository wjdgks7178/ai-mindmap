# sklearn TimeSeriesSplit

> 시간 순서를 지키며 "과거로 학습 → 바로 뒤 미래로 검증"을 여러 번 반복하게 해 주는 scikit-learn의 교차검증기. 미래 데이터로 학습하는 누수를 막는다.

## 쉽게 말하면
일반 K-fold는 카드를 섞어 나눈다. 시계열에서 그러면 "내일 주가를 알고 어제를 맞히는" 반칙이 된다. TimeSeriesSplit은 달력을 넘기듯 학습 구간을 조금씩 늘려 가며, 항상 학습 구간 바로 뒤를 시험지로 쓴다.

## 자세히
(scikit-learn 공식 문서 기준)
- 시그니처: `TimeSeriesSplit(n_splits=5, *, max_train_size=None, test_size=None, gap=0)`.
- k번째 분할에서 앞 k개 조각이 학습, (k+1)번째 조각이 테스트. 학습 구간은 매번 이전의 상위집합이 된다(확장 창).
- `test_size` 기본값은 `n_samples // (n_splits + 1)`. 직접 정해 매 폴드 시험 길이를 고정할 수 있다.
- `max_train_size`를 주면 학습 창 길이에 상한이 생겨 **슬라이딩 창**처럼 쓸 수 있다.
- `gap`: 학습 끝에서 테스트 직전 몇 개를 비운다. 래그·롤링 평균 특성이 경계를 넘어 정보를 새게 하는 것을 막는다.
- 문서 주의: 표본이 **등간격**이어야 폴드별 시험 기간이 같아 점수를 비교할 수 있다.
- 직접 확인한 문서 예시(12개, n_splits=3, test_size=2): Fold0 Train=0~5/Test=6,7, Fold1 Train=0~7/Test=8,9, Fold2 Train=0~9/Test=10,11. `gap=2`이면 Fold0은 Train=0~3/Test=6,7.

## 그림으로 보기
```mermaid
flowchart LR
    F0["폴드0: 학습 짧음 → 시험"] --> F1["폴드1: 학습 늘어남 → 시험"]
    F1 --> F2["폴드2: 학습 더 늘어남 → 시험"]
```
```mermaid
flowchart LR
    T["학습 구간"] --> G["gap 비움"]
    G --> V["테스트 구간"]
```

## 예시
```python
from sklearn.model_selection import TimeSeriesSplit, cross_val_score
tscv = TimeSeriesSplit(n_splits=5, test_size=30, gap=7)
scores = cross_val_score(model, X, y, cv=tscv, scoring="neg_mean_absolute_error")
```
일 단위 매출 데이터에서 30일씩 시험하고, 7일 래그 특성의 누수를 gap=7로 막는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| KFold(shuffle) | 순서를 섞음 → 시계열에 누수 |
| TimeSeriesSplit | 순서 유지, 학습 확장 |
| [백테스팅](#backtesting-time-series) | 같은 아이디어를 일반화한 개념 |

## 더 읽을거리
- [sklearn TimeSeriesSplit 문서](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) — 파라미터와 폴드 예시.
