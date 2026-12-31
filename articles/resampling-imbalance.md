# 리샘플링 (불균형 데이터)

> 클래스 비율이 심하게 기울어진 학습 데이터에서 소수 클래스를 늘리거나(오버샘플링) 다수 클래스를 줄여서(언더샘플링) 비율을 맞추는 방법. 반드시 **학습 데이터에만** 적용해야 한다.

## 쉽게 말하면
교실에 학생 99명은 오른손잡이, 1명은 왼손잡이일 때 왼손잡이 연습을 시키려면 그 1명을 반복해 연습시키거나(오버샘플링), 오른손잡이 시간을 줄이거나(언더샘플링) 해야 한다. 다만 시험(평가)은 원래 교실 비율 그대로 봐야 공정하다.

## 자세히
(출처: imbalanced-learn 공식 문서의 Over-sampling·Common pitfalls 페이지 열람 2026-12-31.)
- **무작위 오버샘플링**: 소수 클래스를 복원 추출로 복제한다. 새 정보는 없고, 같은 샘플이 반복돼 과적합할 수 있다. 문서 예시는 비율 0.01·0.05·0.94의 3클래스를 클래스당 4,674개로 맞췄다.
- **SMOTE**: 소수 샘플 x와 가까운 이웃 하나를 골라 둘 사이 선분 위에 새 점을 만든다. x_new = x + λ × (이웃 − x), λ는 0~1 난수. 단순 복제보다 퍼지지만 이상치와 정상 샘플을 잇는 점이 생길 수 있다. 범주형 변수는 `SMOTENC`·`SMOTEN`을 써야 한다. ADASYN, Borderline-SMOTE 등 변형이 있다.
- **언더샘플링**: 다수 클래스를 무작위로 버리는 `RandomUnderSampler`, 경계 근처 겹치는 쌍을 정리하는 Tomek links 등. 데이터가 줄어 정보 손실이 생긴다.
- **가장 흔한 실수 — 데이터 누수**: 전체 데이터를 먼저 리샘플링한 뒤 분할·교차검증하면 시험 데이터의 비율이 인위적으로 바뀌어 다수 클래스 편향이 가려지고, 시험으로 쓸 샘플의 정보가 섞인다. 문서 예(성인 인구조사 데이터, 양성 약 1.1%, 균형 정확도): 리샘플링 없음 CV 0.609, **잘못된 방식** CV 0.724인데 따로 둔 데이터에서는 0.698로 떨어졌고, **올바른 파이프라인** CV 0.732·따로 둔 데이터 0.727로 두 점수가 일치했다. 파이프라인은 각 폴드의 학습 부분에만 리샘플링한다.
- **리샘플링 말고 가능한 것**: 클래스 가중치, 임계값 이동([비용 반영 평가](#cost-sensitive-metric)), 더 적합한 지표 선택([정확도의 함정](#accuracy-trap-imbalanced)). 리샘플링은 확률 보정을 어긋나게 할 수 있어 확률을 그대로 쓰는 곳에서는 주의가 필요하다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
    D["원본 데이터"] --> S["학습/평가 분할 먼저"]
    S --> TR["학습 데이터"] --> RS["리샘플링"] --> M["모델 학습"]
    S --> TE["평가 데이터<br/>원래 비율 유지"] --> EV["평가"]
    M --> EV
```

```mermaid
flowchart TD
    A["소수 클래스 점 x"] --> B["가까운 이웃 z 선택"]
    B --> C["x와 z 사이 선분 위에<br/>새 점 생성 (SMOTE)"]
```

## 예시
```python
from imblearn.pipeline import Pipeline
from imblearn.under_sampling import RandomUnderSampler
pipe = Pipeline([("sampler", RandomUnderSampler()), ("clf", model)])
# cross_val_score(pipe, X, y, scoring="balanced_accuracy")
```
- 교육: 같은 데이터로 "먼저 리샘플링 후 검증"과 "파이프라인 안 리샘플링"의 점수를 비교하게 해, 점수가 높게 나온 쪽이 오히려 틀렸음을 체험시킨다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 오버샘플링 | 소수 늘림, 과적합·복제 위험 |
| 언더샘플링 | 다수 줄임, 정보 손실 |
| SMOTE | 합성 샘플 생성형 오버샘플링 |
| 클래스 가중치 | 데이터는 그대로, 손실에서 소수 오류를 더 크게 반영 |
| [다수 클래스 기준선](#majority-baseline) | 개선 여부를 재는 비교 기준 |

## 더 읽을거리
- [Over-sampling (imbalanced-learn)](https://imbalanced-learn.org/stable/over_sampling.html) — 무작위 복제와 SMOTE.
- [Common pitfalls (imbalanced-learn)](https://imbalanced-learn.org/stable/common_pitfalls.html) — 리샘플링 데이터 누수와 파이프라인.
