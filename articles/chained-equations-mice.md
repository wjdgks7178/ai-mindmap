# 연쇄 방정식(MICE)

> 결측이 있는 열마다 "다른 열로 그 열을 예측하는 회귀"를 세워 돌아가며 결측을 채우는 방법이다. 이름은 R의 MICE(Multivariate Imputation by Chained Equations) 패키지에서 왔고, scikit-learn에서는 `IterativeImputer`가 이를 따른다.

## 쉽게 말하면
퍼즐 조각이 여러 개 빠졌을 때, 한 조각을 주변 그림으로 짐작해 채우고, 그 조각이 생기면 다음 빈칸 추측이 더 나아지는 식으로 한 바퀴씩 돌며 다듬는 것이다.

## 자세히
(scikit-learn 저장소 `doc/modules/impute.rst`를 2026-11-29에 직접 읽음.)
- **원리**: 결측이 있는 각 열을 차례로 출력 y, 나머지 열을 입력 X로 두고, y가 알려진 행으로 회귀를 학습한 뒤 y의 결측을 예측한다. 이를 모든 열에 대해 하고, `max_iter` 라운드 반복한다. 마지막 라운드 결과를 반환한다(라운드 로빈).
- **예**: 두 번째 열이 첫 번째의 2배라는 관계를 학습해 `[nan, 2]`→`[1, 2]`, `[6, nan]`→`[6, 12]`로 채운다(문서 예시).
- **수렴**: `sample_posterior=False`이면 연속 라운드의 변화가 `tol` 미만일 때 조기 종료. 그러나 실제로는 값이 수렴하지 않는 경우가 많고 고정점 도달이 보장되지 않는다. 반복 횟수는 시간 예산과의 균형으로 본다.
- **예측이 목적일 때의 조언(문서)**: Le Morvan과 Varoquaux가 보고한 대로 대체 정확도를 높여도 다운스트림 성능 향상은 작다(수확 체감). 작고 고정된 `max_iter`(예: 10)에 결측 지시자(`add_indicator`)와 표현력 있는 모델을 쓰는 편을 권한다. 데이터 복원이 목적이면 `max_iter>50`과 대체기 선택이 더 중요하다.
- **유연성**: 회귀기를 바꿔 R의 missForest(랜덤 포레스트)처럼 쓸 수 있다.
- **다중 대체와의 차이**: R의 MICE는 m개의 대체본을 만들지만 scikit-learn은 단일 대체본을 반환한다. `sample_posterior=True`로 시드를 바꿔 반복 적용하면 다중 대체를 흉내 낼 수 있다. 예측·분류에서 단일 대 다중이 얼마나 유용한지는 문서도 "열린 문제"라고 한다. `transform`은 샘플 수를 바꿀 수 없어 한 번의 호출로 다중 대체는 못 한다.
- **주의(제안)**: 학습 데이터로만 fit하고 검증·서빙에는 transform만 적용(누수 방지), 파이프라인 안에 넣기.

## 그림으로 보기
```mermaid
flowchart TD
  S["열 A 결측"] --> R1["B·C로 A 회귀"] --> F1["A 채움"]
  F1 --> R2["A·C로 B 회귀"] --> F2["B 채움"]
  F2 --> R3["A·B로 C 회귀"] --> F3["C 채움"]
  F3 --> L{"max_iter 도달?"}
  L -->|"아니오"| R1
  L -->|"예"| E["마지막 라운드 결과 반환"]
```
```mermaid
flowchart LR
  A["단일 대체"] --> P["예측 파이프라인"]
  B["다중 대체 m개"] --> U["불확실성 추정"]
```

## 예시
```python
from sklearn.experimental import enable_iterative_imputer  # 버전에 따라 필요
from sklearn.impute import IterativeImputer
imp = IterativeImputer(max_iter=10, random_state=0, add_indicator=True)
X_train_imp = imp.fit_transform(X_train)
X_test_imp = imp.transform(X_test)
```
- 교육 활용: 평균 대체와 비교해 열 사이 관계가 보존되는지 산점도로 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MICE(연쇄 방정식) | 열별 회귀를 돌려가며 대체 |
| 평균 대체 | 열 평균 하나로 채움, 관계 무시 |
| [IterativeImputer](#iterative-imputer) | scikit-learn 구현 |

## 더 읽을거리
- [scikit-learn 문서 소스: impute.rst (GitHub)](https://github.com/scikit-learn/scikit-learn/blob/main/doc/modules/impute.rst) — 이 글의 근거.
