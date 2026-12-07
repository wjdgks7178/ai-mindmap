# 전처리 데이터 누수

> 테스트(또는 미래) 데이터의 정보가 전처리 단계에서 학습에 새어 들어가 성능이 실제보다 좋게 보이는 문제. 스케일링·특징 선택·PCA·결측 대체를 데이터를 나누기 전에 전체에 적용하면 일어난다.

## 쉽게 말하면
시험 문제를 미리 본 학생이 "공부 방식을 정리"하고 시험을 보면 점수가 좋게 나오지만 새로운 시험에서는 그만큼 못 푼다. 전처리가 테스트 데이터를 훔쳐보면 모델은 그 시험지에 맞게 다듬어진 셈이라 점수가 부풀려진다.

## 자세히
(scikit-learn 「Common pitfalls and recommended practices」의 Data leakage 절을 읽고 정리, 같은 코드를 직접 실행해 재현)
- **정의(문서)**: 예측 시점에 알 수 없는 정보를 모델 구축에 쓰는 것. 교차검증 같은 추정이 지나치게 낙관적이 되고 운영(새 데이터)에서 성능이 떨어진다.
- **원칙(문서)**: 테스트 데이터에 `fit`을 호출하지 않는다. 평균으로 정규화한다면 그 평균은 전체가 아니라 학습 부분에서 구해야 한다. 먼저 학습/테스트로 나눈 뒤 전처리하고, 학습에 `fit_transform`, 테스트에는 `transform`만 쓴다. `Pipeline`을 쓰면 교차검증·튜닝에서도 각 단계가 올바른 부분에만 fit된다.
- **문서의 극적인 예(특징 선택)**: 표본 200개, 무작위 특징 10,000개, 무작위 이진 라벨(정답이 있을 수 없는 데이터). 전체 데이터로 `SelectKBest(k=25)`를 먼저 하고 나누면 정확도 0.76. 먼저 나누고 학습 데이터로만 선택하면 0.5(우연 수준). 문서는 같은 위험이 `StandardScaler`, `SimpleImputer`, `PCA` 등 거의 모든 변환에 있다고 말한다.
- **직접 재현**: 같은 코드(`RandomState(42)`, `HistGradientBoostingClassifier`)로 0.76(누수)과 0.5(분리)를 그대로 얻었다. 파이프라인을 `cross_val_score`에 넣은 값은 0.43±0.05(정답이 없는 데이터이니 우연 수준이 맞다). 누수 상태(선택을 전체에 한 뒤)로 교차검증하면 0.80이 나왔다. 정답이 없는 데이터에서 80% 정확도가 나오는 셈이다.
- **교훈(해석)**: 라벨을 쓰는 단계(특징 선택, 타깃 인코딩)는 누수가 특히 크다. 라벨을 안 쓰는 스케일링의 누수는 상대적으로 작은 편이지만 같은 규칙을 지킨다.
- **놓치기 쉬운 곳**: 시계열에서 미래 통계를 쓰는 것, 같은 사용자의 행이 학습과 테스트에 갈라지는 것도 비슷한 누수다(일반 지식).

## 그림으로 보기
```mermaid
flowchart TB
    subgraph 잘못
    A1["전체 데이터"] --> B1["특징 선택·스케일링"] --> C1["분할"] --> D1["평가 0.76"]
    end
    subgraph 올바름
    A2["전체 데이터"] --> B2["먼저 분할"] --> C2["학습 데이터로만 fit"] --> D2["테스트는 transform만 → 0.5"]
    end
```

```mermaid
flowchart LR
    P["Pipeline(전처리 + 모델)"] --> CV["cross_val_score"] --> F["폴드마다 학습 부분으로만 fit"]
```

## 예시
```python
from sklearn.pipeline import make_pipeline
pipe = make_pipeline(StandardScaler(), SelectKBest(k=25), LogisticRegression())
cross_val_score(pipe, X, y)
```
전처리를 Pipeline 안에 넣으면 교차검증 때 자동으로 누수가 막힌다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [특징 표준화](#feature-standardization) | 학습 데이터로만 fit해야 하는 대표 전처리 |
| 과적합 | 모델이 학습 데이터에 맞춰짐. 누수는 평가가 오염된 것 |
| [평가 오염(검증 재사용)](#validation-set-leakage) | 하이퍼파라미터 선택에 쓴 데이터로 평가하는 비슷한 문제 |

## 더 읽을거리
- [scikit-learn: Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html) — 데이터 누수, Pipeline
