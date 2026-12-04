# micro·macro·weighted 평균

> 여러 클래스를 분류할 때 클래스별 정밀도·재현율을 **하나의 숫자로 합치는 세 가지 방법**이다. micro는 전체를 한 덩어리로 세고, macro는 클래스 점수를 똑같은 무게로 평균하며, weighted는 클래스의 실제 표본 수로 가중평균한다.

## 쉽게 말하면
학교 시험 평균을 낼 때 ① 모든 학생 점수를 한꺼번에 평균(micro), ② 반별 평균을 낸 뒤 반 평균끼리 다시 평균(macro, 작은 반도 똑같이 반영), ③ 반별 평균을 반 인원수로 가중해서 평균(weighted)하는 것과 같다.

## 자세히
(출처: scikit-learn 문서 `precision_recall_fscore_support`를 열어 확인하고, scikit-learn 1.9.1에서 문서의 예제를 직접 실행해 수치를 확인함, 2026-12-04.)
- **micro(문서)**: "전체 참양성·거짓음성·거짓양성을 세어 **전역적으로** 계산." 다중 클래스 단일 레이블에서는 정확도와 같아진다(아래 예에서 세 값이 모두 0.333).
- **macro(문서)**: "각 레이블의 지표를 구해 **가중 없이 평균**. 레이블 불균형을 고려하지 않는다." 희귀 클래스도 흔한 클래스와 똑같이 반영한다.
- **weighted(문서)**: "지지도(각 레이블의 실제 개수)로 가중한 평균. macro가 불균형을 반영하도록 바꾼 것이며, **F-점수가 정밀도와 재현율 사이에 있지 않을 수 있다**."
- **samples·binary·None(문서)**: samples는 다중 레이블에서 인스턴스별 평균, binary는 이진 분류의 양성 클래스만, None은 클래스별 값을 그대로 반환.
- **직접 실행한 예(문서와 동일)**: `y_true=[cat,dog,pig,cat,dog,pig]`, `y_pred=[cat,pig,dog,cat,cat,dog]`
  - macro 정밀도 0.222, 재현율 0.333, F1 0.267
  - micro 정밀도·재현율·F1 모두 0.333
  - weighted는 이 데이터가 클래스당 2개씩 균형이라 macro와 같다.
  - 클래스별(pig, dog, cat): 정밀도 [0, 0, 0.667], 재현율 [0, 0, 1.0], F1 [0, 0, 0.8].
- **고르는 법(해석)**: 희귀 클래스 성능이 중요하면 macro, 전체 샘플 기준 성능이면 micro, 불균형을 반영한 대표값이면 weighted. **어떤 평균인지 반드시 함께 보고**한다.

## 그림으로 보기
```mermaid
flowchart TD
  C["클래스별 TP·FP·FN"] --> MI["micro: 합쳐서 한 번 계산"]
  C --> MA["macro: 클래스 점수의 단순 평균"]
  C --> WE["weighted: 지지도로 가중평균"]
```
```mermaid
flowchart LR
  I["희귀 클래스를 중시"] --> MA2["macro"]
  J["전체 샘플 기준"] --> MI2["micro"]
  K["불균형 반영 대표값"] --> WE2["weighted"]
```

## 예시
```python
from sklearn.metrics import precision_recall_fscore_support as f
f(y_true, y_pred, average='macro')     # (0.222, 0.333, 0.267, None)
f(y_true, y_pred, average=None, labels=['pig','dog','cat'])
```
- 고객 문의 분류에서 "환불" 클래스가 드물지만 중요하면 macro 평균이 이를 숨기지 않는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| micro | 전체를 한 덩어리로 계산 |
| macro | 클래스 단순 평균, 희귀 클래스 영향 큼 |
| weighted | 지지도 가중, 불균형 반영 |
| [0으로 나눔 처리](#zero-division-metrics) | 평균에 들어가는 값이 정의되지 않을 때 |

## 더 읽을거리
- [precision_recall_fscore_support (scikit-learn)](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html) — average 옵션 정의(열어 확인, 예제 직접 실행).
