# 학습률 감소와 스트림 후반 데이터

> SGD 계열은 학습이 진행될수록 **학습률(스텝 크기)을 줄이는 스케줄**을 쓰는 경우가 많아, 데이터 스트림 **뒤쪽에 도착한 샘플의 영향이 작아지는** 성질이 있다. 점진 학습에서 의도치 않은 편향의 원인이 된다.

## 쉽게 말하면
학기 초에는 새 내용을 크게 받아들이고, 학기가 갈수록 "이미 아는 것"을 고집하는 학생과 같다. 마지막에 새로 배운 중요한 내용이 있어도 반영 폭이 작다.

## 자세히
(scikit-learn 공식 문서 "SGD" 및 "Scaling strategies" 기준)
- **학습률 스케줄(`learning_rate`)**: `'optimal'` = η(t) = 1 / (α·(t₀ + t))(`SGDClassifier` 기본, Bottou의 휴리스틱으로 t₀ 결정), `'invscaling'` = η₀ / t^power_t(`SGDRegressor` 기본), `'constant'`(고정 `eta0`), `'adaptive'`(기준에 도달하면 학습률을 5로 나누고 `1e-6` 아래로 떨어지면 중단). t는 지금까지의 시간 스텝 수.
- **스트림 후반 영향 감소**: `optimal`·`invscaling`에서는 t가 커질수록 η가 작아져 **늦게 온 샘플이 모델을 덜 바꾼다.** Scaling strategies 문서도 `SGD*`의 학습률이 시간에 따라 줄어 스트림 뒤쪽에 도착한 서로 다르지만 올바르게 라벨된 예시에 덜 가중치를 준다고 경고한다.
- **의미**: 데이터 분포가 시간에 따라 바뀌는(드리프트) 스트림이라면, 오래된 분포에 맞춘 모델이 굳어져 새 패턴을 늦게 배운다.
- **대응**:
  - `learning_rate='constant'`로 일정한 학습률을 유지해 최근 데이터를 계속 반영(대신 노이즈에 민감, 학습률 튜닝 필요).
  - 주기적으로 모델을 재학습하거나 슬라이딩 윈도우로 최근 데이터만 쓴다.
  - 평균 SGD(`average=True`)는 마지막 가중치가 아니라 모든 갱신의 **평균 가중치**를 쓰며 더 큰·일정한 학습률을 쓸 수 있다.
  - 특징 스케일링: SGD는 스케일에 민감하므로 표준화나 [0,1] 스케일링(단어 빈도처럼 고유 스케일이 있는 특징은 불필요).
- **실무 팁(문서)**: 데이터를 셔플할 것(`shuffle=True` 기본), SGD는 약 10⁶ 샘플 정도에서 수렴하므로 `max_iter` 첫 추정은 ⌈10⁶/n⌉.
- **한계**: `partial_fit`은 한 에폭만 수행하고 수렴·조기 종료·학습률 조정은 사용자가 관리한다([classes 인자](#classes-parameter-partial-fit)).

## 그림으로 보기
```mermaid
flowchart LR
    T1["초반 샘플<br/>η 큼 → 크게 반영"] --> T2["중반"] --> T3["후반 샘플<br/>η 작음 → 조금만 반영"]
```
```mermaid
flowchart TB
    S["스트림 드리프트"] --> D["감소 스케줄: 새 패턴 늦게 학습"]
    S --> C["constant η·윈도우·재학습: 최근 반영"]
```

## 예시
```python
from sklearn.linear_model import SGDClassifier
# 최근 데이터를 계속 반영하고 싶을 때
clf = SGDClassifier(learning_rate="constant", eta0=0.01)
# 평균 SGD
clf2 = SGDClassifier(average=True, learning_rate="constant", eta0=0.01)
```
스팸 필터에서 새 수법이 등장해도 후반 샘플의 반영이 느린 문제를 완화한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 학습률 감소 | 시간이 갈수록 스텝을 줄임(수렴 안정) |
| 일정한 학습률 | 최근 데이터 반영 지속, 노이즈 민감 |
| 개념 드리프트 | 데이터 분포가 변하는 현상 |
| [미니배치 크기](#minibatch-size-tuning) | 한 번에 갱신하는 데이터 양 |

## 더 읽을거리
- [scikit-learn: Stochastic Gradient Descent](https://scikit-learn.org/stable/modules/sgd.html) — 학습률 스케줄·평균 SGD·팁(열어서 읽음)
- [scikit-learn: Scaling strategies](https://scikit-learn.org/stable/computing/scaling_strategies.html) — 후반 데이터 가중치 경고(열어서 읽음)
