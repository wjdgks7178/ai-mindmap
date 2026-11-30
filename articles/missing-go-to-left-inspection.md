# 결측 방향 확인(missing_go_to_left)

> `HistGradientBoosting`이 학습한 트리에서 **결측값이 분기마다 왼쪽·오른쪽 중 어디로 가는지**는 일반 텍스트 출력에 잘 드러나지 않는다. 노드 속성 `missing_go_to_left`로 직접 확인해야 "모델이 결측을 단서로 쓰는가"를 알 수 있다.

## 쉽게 말하면
미로에서 "빈 칸(결측)이 있는 사람은 어느 문으로 가나"가 문마다 정해져 있는데 안내판에는 숫자 기준만 적혀 있다. 그 숨은 방향 표시를 열어 보면, 모델이 빈 칸 자체를 길잡이로 쓰는지 알 수 있다.

## 자세히
(scikit-learn 앙상블 문서의 결측 처리 설명을 확인하고, 아래 결과는 이 세션에서 scikit-learn 1.9.1로 **직접 실행한 값**이다. 접근 경로는 비공개 속성이라 버전이 바뀌면 깨질 수 있다.)
- **배경(문서)**: `HistGradientBoosting*`은 분기마다 결측 샘플을 왼쪽·오른쪽 자식 중 이득이 큰 쪽으로 보내도록 학습하며, 학습에 결측이 없었다면 샘플이 가장 많은 자식으로 보낸다([범주형 결측 범주 처리](#hgb-categorical-missing-category)).
- **직접 확인 방법**: 학습한 모델의 첫 번째 트리 `m._predictors[0][0].nodes`는 구조화 배열이고 필드는 `value, count, feature_idx, num_threshold, missing_go_to_left, left, right, gain, depth, is_leaf, bin_threshold, is_categorical, bitset_idx`이다. 리프가 아닌 노드마다 `feature_idx`, `num_threshold`, `missing_go_to_left`를 출력하면 된다. `_predictors`는 밑줄로 시작하는 **비공개 속성**이며 공식 API가 아니다.
- **직접 실험**: x1은 정답과 연관된 변수, x2는 값은 잡음이지만 정답=1일 때 더 자주 비어 있다(50% 대 5%). 트리 1개, 깊이 3.
  | 노드 | 변수 | 임계값 | missing_go_to_left |
  |---|---|---|---|
  | 0 | x1 | −0.007 | 1 |
  | 1 | **x2** | **inf** | 0 |
  | 2 | x1 | −0.301 | 1 |
  | 5 | x1 | −0.648 | 0 |
  | 8 | x1 | 0.436 | 0 |
  | 9 | **x2** | **inf** | 0 |
  | 12 | x1 | 0.706 | 0 |
- **읽는 법**: x2 노드의 임계값이 **inf**다. 모든 관측값은 임계값 이하라서 왼쪽으로 가고, `missing_go_to_left=0`이므로 **결측만 오른쪽**으로 간다. 즉 이 노드는 "x2가 비었는가 여부"로 나누는 순수한 **결측 분기**다. 값은 정보가 없지만 결측 여부를 쓴다는 것을 이 속성이 드러낸다. 노드 번호별 의미는 `inf` 임계값을 찾는 방식으로 읽었다(내 해석, 문서에 이 규칙이 적힌 것은 확인 못 함).
- **용도(제안)**: ① 결측 분기가 나오는 변수는 [정보성 결측](#informative-vs-random-missingness) 후보 ② [결측 마스크 순열 중요도](#permutation-importance-missing-mask)와 함께 확인 ③ 배포 때 결측 이유가 바뀔 위험 변수를 목록화 ④ 모델 카드에 기록([모델 카드의 결측 서술](#model-card-missingness-note)).
- 한계: 트리가 많으면 노드를 집계하는 스크립트가 필요하다. 비공개 속성 의존이라 업그레이드 시 재확인해야 한다.

## 그림으로 보기
```mermaid
flowchart TD
  R["루트: x1 ≤ -0.007<br/>결측은 왼쪽"] --> L["왼쪽 자식"]
  R --> RT["오른쪽 자식"]
  L --> N["x2 ≤ inf<br/>관측=왼쪽, 결측=오른쪽"]
```
```mermaid
flowchart LR
  A["임계값 inf"] --> B["모든 관측값은 왼쪽"]
  B --> C["결측만 오른쪽: 순수 결측 분기"]
```

## 예시
```python
tree = model._predictors[0][0]            # 비공개 속성, 버전 확인 필요
for i, nd in enumerate(tree.nodes):
    if not nd["is_leaf"]:
        print(i, nd["feature_idx"], nd["num_threshold"], int(nd["missing_go_to_left"]))
```
- 교육: 임계값이 inf인 노드를 찾아 "결측 여부만으로 나눈 분기"를 표시하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| missing_go_to_left | 노드별 결측이 가는 방향(0 또는 1) |
| 임계값 inf | 관측값은 모두 한쪽, 결측은 반대쪽: 순수 결측 분기 |
| 순열 중요도 | 모델 의존도를 성능 변화로 재는 방법 |
| [결측 표시 열](#missing-indicator-column) | 결측 정보를 변수로 명시적으로 넣는 방법 |

## 더 읽을거리
- [scikit-learn: Ensembles — Missing values support](https://scikit-learn.org/stable/modules/ensemble.html) — 학습된 결측 방향 설명.
