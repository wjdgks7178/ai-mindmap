# balanced_subsample

> 랜덤 포레스트의 `class_weight="balanced_subsample"`은 클래스 가중치를 전체 데이터가 아니라 트리마다 뽑은 부트스트랩 표본의 클래스 비율로 계산한다. 그래서 모든 트리에서 클래스별 총 가중치가 같아진다.

## 쉽게 말하면
시험 문제를 뽑을 때마다 "오늘 뽑은 문제에서 어려운 문제가 적게 나왔으니 오늘만 어려운 문제에 가산점을 더 주자"고 매번 다시 계산하는 것이다. 전체 문제 은행 비율로 고정 가산점을 주는 방식(`balanced`)은 어쩌다 어려운 문제가 많이 나온 날에도 같은 가산점을 준다.

## 자세히
(scikit-learn 1.9.1의 `RandomForestClassifier` 문서와 소스(`ensemble/_forest.py`)를 직접 읽고, 아래 시뮬레이션을 직접 실행. 2026-11-29.)
- **문서 설명**: `"balanced"`는 입력 데이터의 클래스 빈도에 반비례해 가중치를 `n_samples / (n_classes * np.bincount(y))`로 정한다. `"balanced_subsample"`은 같지만 트리마다 그 트리의 부트스트랩 표본을 기준으로 계산한다. 가중치는 `fit`에 넘긴 `sample_weight`와 곱해진다.
- **소스에서 본 구현**: 부트스트랩 인덱스의 빈도 `np.bincount(indices)`를 샘플 가중치로 쓰고, `balanced_subsample`이면 `compute_sample_weight("balanced", y, indices=indices)`를 추가로 곱한다.
- **직접 시뮬레이션**(양성 10%인 100건, 트리별 부트스트랩 100건 추출, 4번 반복): 소수 클래스 개수가 4, 11, 5, 14로 흔들릴 때
  | 방식 | 부트스트랩 표본 안 클래스별 총 가중치 (다수, 소수) |
  |---|---|
  | `balanced`(전체 기준 고정 가중치 0.556·5.0) | (53.3, 20.0), (49.4, 55.0), (52.8, 25.0), (47.8, 70.0)로 트리마다 불균형이 흔들림 |
  | `balanced_subsample` | 매번 (50.0, 50.0)으로 균형 |
  소수 클래스가 적게 뽑힌 트리에서는 `balanced`가 소수 클래스를 덜 반영하고, 많이 뽑힌 트리에서는 과대 반영하는 반면 `balanced_subsample`은 매번 균등하다.
- **언제 쓰나(제안)**: 클래스 불균형이 크고 소수 클래스 표본이 적을수록 부트스트랩 변동이 커서 효과가 크다. 다만 소수 클래스를 균등하게 맞추는 것이 최선의 임계값·정밀도를 보장하지는 않으므로 PR 곡선이나 확률 보정을 따로 점검한다.
- **적용 범위**: 문서상 트리 앙상블(랜덤 포레스트)의 옵션이며, 부트스트랩을 하지 않는 설정(`bootstrap=False`)에서는 트리별 표본이 전체와 같아 `balanced`와 사실상 같다(제안: 직접 확인 필요).
- **주의**: 소수 클래스에 매우 큰 가중치(위 예에서 최대 약 36배)가 곱해지면 소수 표본 몇 개에 트리가 민감해질 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  D["전체 데이터"] --> B1["트리 1 부트스트랩"]
  D --> B2["트리 2 부트스트랩"]
  B1 --> W1["표본 내 비율로 가중치 계산"]
  B2 --> W2["표본 내 비율로 가중치 계산"]
```
```mermaid
flowchart TD
  A["balanced: 전체 기준 고정 가중치"] --> X["트리별 클래스 총합 흔들림"]
  S["balanced_subsample"] --> Y["트리마다 클래스 총 가중치 균등"]
```

## 예시
```python
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(n_estimators=300, class_weight="balanced_subsample", random_state=0)
```
- 교육 활용: 위 시뮬레이션을 노트북으로 재현해 두 방식의 차이를 표로 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `balanced_subsample` | 트리별 부트스트랩 기준 가중치 |
| [class_weight balanced](#class-weight-balanced) | 전체 데이터 기준 고정 가중치 |
| 오버샘플링(SMOTE) | 데이터를 늘림, 가중치는 그대로 |

## 더 읽을거리
- [scikit-learn RandomForestClassifier 문서](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html) — class_weight 설명.
- [scikit-learn 소스: ensemble/_forest.py (GitHub)](https://github.com/scikit-learn/scikit-learn/blob/main/sklearn/ensemble/_forest.py) — 트리별 가중치 구현.
