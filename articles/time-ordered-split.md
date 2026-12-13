# 시간 순 분할

> 데이터를 무작위로 섞지 않고 **시간 순서대로 잘라, 과거로 학습하고 그 이후로 평가**하는 분할 방식. 미래 정보가 학습에 새는 것을 막고, 운영에서 실제로 겪을 상황을 흉내 낸다.

## 쉽게 말하면
일기예보 모델을 평가한다면 어제까지의 기록으로 배우게 하고 오늘·내일 날씨를 맞히게 해야 한다. 내일 날씨까지 공부시킨 뒤 내일을 맞히게 하면 정답을 이미 본 셈이다.

## 자세히
(Google Rules of ML과 scikit-learn 1.10.0의 `TimeSeriesSplit` 참조 문서를 2026-12-13에 읽었다.)
- **왜 필요한가(Rules of ML Rule #33)**: "1월 5일까지 데이터로 모델을 만들었다면 1월 6일 이후 데이터로 테스트하라." 새 데이터에서의 성능은 학습 성능에 가깝되 다소 낮은 것이 정상이다. 무작위 분할은 같은 시기의 비슷한 행이 양쪽에 들어가 점수를 부풀린다(이 부분은 일반 원칙).
- **Rule #37**: 보류 세트 성능과 "다음 날" 성능 사이에 큰 격차가 나면 시간에 민감한 특징이 모델을 갉아먹는다는 신호일 수 있다.
- **`TimeSeriesSplit`(scikit-learn)**
  - 시그니처: `TimeSeriesSplit(n_splits=5, *, max_train_size=None, test_size=None, gap=0)`.
  - `KFold`는 미래로 학습하고 과거로 평가할 수 있어서 이를 막는다. k번째 분할에서 앞의 k개 접힘(fold)이 학습, (k+1)번째가 테스트이며, 학습 세트는 뒤로 갈수록 커진다.
  - `gap`: 각 학습 세트 끝에서 테스트 직전 몇 개 표본을 빼는 값. 라벨이 나중에 확정되는 경우(예: 구매 후 환불) 누수를 줄이는 완충으로 쓸 수 있다(용도 설명은 이 지도의 해석).
  - 표본은 시간 간격이 일정해야 각 테스트 접힘이 같은 기간을 덮는다고 문서가 적는다.
  - 문서 예(12개 표본, `n_splits=3, test_size=2`): 학습 [0~5]→테스트 [6,7], 학습 [0~7]→[8,9], 학습 [0~9]→[10,11].
- **주의(일반 원칙)**: 같은 사용자·같은 상품이 여러 행이면 시간 분할에 그룹 분할을 함께 고려한다. 계절성이 있으면 최소 1주기 이상이 학습에 들어가야 한다.
- 평가 세트가 운영 시점과 멀어지는 문제는 [평가 세트 낡음](#eval-set-staleness)과 이어진다.

## 그림으로 보기
```mermaid
flowchart LR
  A["과거"] --> B["학습 구간"]
  B --> G["gap"]
  G --> C["평가 구간"]
  C --> D["미래(운영)"]
```
```mermaid
flowchart TD
  F0["Fold0: 학습 1 → 테스트 2"] --> F1["Fold1: 학습 1~2 → 테스트 3"]
  F1 --> F2["Fold2: 학습 1~3 → 테스트 4"]
```

## 예시
```python
from sklearn.model_selection import TimeSeriesSplit
tscv = TimeSeriesSplit(n_splits=3, test_size=2, gap=2)
for tr, te in tscv.split(X):
    print(tr, te)   # 학습 인덱스는 항상 테스트보다 앞
```
- 쇼핑몰 구매 예측: 1~10월로 학습, 11월로 평가. 12월 대목은 따로 검증한다.
- 교육 소재: 같은 데이터를 무작위 분할과 시간 순 분할로 평가해 점수 차이를 비교하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 무작위 분할(`KFold` 셔플) | 시간 순서를 무시해 미래 정보가 샐 수 있음 |
| [평가 세트 낡음](#eval-set-staleness) | 세트가 시간이 지나 낡는 문제. 시간 순 분할은 처음 설계 때의 방어 |
| [보류 평가 세트](#held-out-eval-set) | 튜닝에 안 쓰는 최종 세트. 시간 순으로 잘라 만들 수 있음 |

## 더 읽을거리
- [Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml) — Rule 33·37(직접 읽음).
- [TimeSeriesSplit (scikit-learn)](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) — 파라미터와 예시(직접 읽음).
