# 서빙 시 지표 열 차원

> `MissingIndicator`는 기본값(`features="missing-only"`)에서 학습 때 결측이 있던 열만 지표 열로 만든다. 서빙에서 처음 결측이 나타난 열은 지표에 없거나 오류를 일으키므로, 새 결측 패턴이 입력 차원이나 동작을 바꿀 수 있다.

## 쉽게 말하면
학교 출석부에 "결석한 적 있는 학생"만 칸을 만들어 두었는데, 새 학기에 처음 결석한 학생은 칸이 없다. 칸을 새로 만들면 장부 모양이 바뀌어 기존 양식이 깨진다.

## 자세히
(scikit-learn 문서 `impute.rst`를 읽고, scikit-learn 1.9.1에서 아래 코드를 직접 실행해 확인. 2026-11-29.)
- **문서 설명**: `MissingIndicator`는 결측 여부를 이진 행렬로 바꾼다. `features`의 기본값 `'missing-only'`는 fit 시점에 결측이 있던 열의 지표만 반환하고, `'all'`은 모든 열을 반환한다. `SimpleImputer`·`IterativeImputer`의 `add_indicator=True`는 이 지표를 대체 결과 뒤에 붙인다(기본 False).
- **실험 설정**: 학습 데이터 3×3에서 1번 열에만 NaN, 서빙 데이터에서 0번 열에 처음 NaN.
- **결과(직접 실행)**
  - `MissingIndicator()`(기본): fit 결과 지표 열 1개(`features_=[1]`). 서빙 데이터 transform에서 `ValueError: The features [0] have missing values in transform but have no missing values in fit.`
  - `MissingIndicator(error_on_new=False)`: 오류 없이 지표 열 1개(차원 유지) → 0번 열의 새 결측 정보는 사라진다.
  - `MissingIndicator(features="all")`: 지표 열 3개(입력 열 수와 같음) → 새 결측도 기록하고 차원이 고정된다.
  - `SimpleImputer(add_indicator=True)`: 오류 없이 출력 4열(원 3열 + 지표 1열). 0번 열의 새 NaN은 학습 평균(4.0)으로 채워지고 지표에는 표시되지 않는다.
- **함의(제안)**: 모델은 학습 때 지표 열 수에 맞춰 학습되어 있어 차원이 달라지면 서빙이 깨진다. 서빙 입력의 결측 패턴이 학습과 다를 수 있다면 ① `features="all"`로 열 수를 고정하거나 ② 새 결측 발생 경보를 두고 ③ 결측 비율 모니터링을 추가한다.
- **참고**: 완전히 빈 열은 imputer가 기본으로 제거하며 차원이 바뀐다. `keep_empty_features=True`로 유지할 수 있다(문서).

## 그림으로 보기
```mermaid
flowchart LR
  F["fit: 1번 열만 결측"] --> I["지표 열 1개"]
  S["서빙: 0번 열 새 결측"] --> Q{"설정?"}
  Q -->|"기본"| E["ValueError"]
  Q -->|"error_on_new=False"| L["새 결측 정보 손실"]
  Q -->|"features=all"| A["지표 열 3개 유지"]
```
```mermaid
flowchart TD
  M["지표 열 수 = 학습 모델 입력 차원"] --> C["서빙에서 달라지면 파이프라인 오류"]
```

## 예시
```python
from sklearn.impute import MissingIndicator
ind = MissingIndicator(features="all").fit(X_train)   # 열 수 고정
```
- 교육 활용: 학습/서빙 입력 스키마를 일치시키는 것이 왜 중요한지 보여 주는 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `missing-only` | fit에서 결측 있던 열만 |
| `features="all"` | 모든 열, 차원 고정 |
| [MissingIndicator 클래스](#missing-indicator-class) | 지표 변환기 자체 |

## 더 읽을거리
- [scikit-learn 문서 소스: impute.rst (GitHub)](https://github.com/scikit-learn/scikit-learn/blob/main/doc/modules/impute.rst) — Marking imputed values 절.
