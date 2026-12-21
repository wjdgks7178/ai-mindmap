# 셔플 금지 규칙

> 시계열을 훈련·시험으로 나눌 때는 행을 무작위로 섞지 않는다. 시간 순서 자체가 정보이고, 섞으면 미래 값이 훈련에 들어가 점수가 비현실적으로 좋아진다.

## 쉽게 말하면
내일 날씨를 맞히는 모델을 만들면서 학습 자료에 "내일의 날씨"가 섞여 있으면 정답지를 보고 시험을 보는 것이다. 무작위 섞기는 달력의 쪽을 뽑아 섞는 것과 같아서 이웃한 날들이 훈련과 시험에 흩어져 서로 힌트가 된다.

## 자세히
(scikit-learn TimeSeriesSplit 문서 + FPP3 + 직접 실험)
- scikit-learn 문서: `TimeSeriesSplit`은 일반 `KFold`와 달리 **미래 데이터로 훈련하지 않는다**. k번째 분할에서 앞의 k개 조각이 훈련, (k+1)번째 조각이 시험이다([TimeSeriesSplit](#timeseriessplit-sklearn)). FPP3의 교차검증도 "훈련 세트는 시험 관측보다 이전 관측만"이라는 원칙을 따른다([롤링 원점 평가](#rolling-origin-evaluation)).
- **직접 실험**(추세 있는 랜덤 워크 400개, 직전 5개 값으로 다음 값을 예측하는 랜덤 포레스트 50그루, 10개 시계열 평균): **섞은 5겹 KFold의 MSE 1.23**, **시간 순서 5겹 TimeSeriesSplit의 MSE 9.90**. 섞으면 약 8배 낙관적이다. 이 차이에는 ① 이웃한 시점이 훈련·시험에 섞여 힌트가 되는 누출 ② 시간 순서 분할에서는 트리 모델이 훈련 범위를 벗어난 값(추세)을 예측하지 못하는 외삽 한계가 함께 섞여 있다(내 실험은 두 효과를 분리하지 않았다). 어느 쪽이든 섞은 점수는 실제 운영 성능을 나타내지 않는다.
- **시간 순서가 정보인 이유(해석)**: 자기상관 때문에 이웃한 값이 비슷하다. 섞으면 시험 점의 바로 앞뒤가 훈련에 있어 보간(interpolation)이 되고 우리가 풀 문제인 외삽(extrapolation)이 아니다.
- **예외**: 시간 구조가 약하고 행이 서로 독립인 데이터(관측이 독립적인 횡단 자료)라면 섞어도 된다. 하지만 시계열이라 부르는 순간 거의 항상 순서를 지킨다.
- 같이 지킬 규칙: 전처리는 훈련 구간으로만 `fit`([전처리 누수](#preprocessing-leakage-future)), 필요하면 gap([gap으로 누출 줄이기](#split-gap-leakage)).

## 그림으로 보기
```mermaid
flowchart LR
    A["섞은 분할"] --> B["미래·과거가 훈련에 혼재"]
    B --> C["보간 문제 → 낙관적 점수"]
```
```mermaid
flowchart TD
    D["시간 순서 분할"] --> E["과거로 학습"]
    E --> F["미래로 시험"]
    F --> G["운영과 같은 조건"]
```

## 예시
```python
from sklearn.model_selection import TimeSeriesSplit  # shuffle 옵션 자체가 없다
cv = TimeSeriesSplit(n_splits=5)
```
`KFold(shuffle=True)`로 얻은 R²가 0.95인데 시간 순서 분할은 0.4라면 섞은 쪽 점수를 믿으면 안 된다.

## 헷갈리는 것과 비교
| 분할 | 순서 | 용도 |
|---|---|---|
| KFold(shuffle=True) | 섞음 | 독립 표본 |
| TimeSeriesSplit | 유지 | 시계열 |
| 그룹 KFold | 그룹 단위 | 환자·고객 단위 독립 |
| [시험 구간 길이 규칙](#test-set-length-rule) | 순서 유지 + 길이 | 평가 설계 |

## 더 읽을거리
- [sklearn TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) — "KFold와 달리 미래 데이터로 학습하지 않는다".
- [FPP3: Evaluating point forecast accuracy](https://otexts.com/fpp3/accuracy.html) — 시계열 교차검증 원칙.
