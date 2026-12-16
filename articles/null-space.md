# 영공간 (null space, kernel)

> 행렬 A에 곱했을 때 **0이 되어 버리는 모든 벡터의 집합**(Ax = 0의 해). 변환 과정에서 "사라지는 방향"이다.

## 쉽게 말하면
3차원 물체를 벽에 그림자로 투영하면 벽에 수직인 방향의 정보는 사라진다. 그 "사라지는 방향"들이 영공간이다. 사라지는 방향이 있으면 그림자만 보고 원래 모양을 복원할 수 없다.

## 자세히
(Wikipedia "Kernel (linear algebra)", 2026-12-16 확인.)
- 정의: 선형 변환 L의 kernel = L(v) = 0인 모든 v. 행렬 A에서는 **Ax = 0의 해 집합**. 항상 정의역의 **부분공간**(0 포함, 덧셈·스칼라배에 닫힘).
- 성질: L(v₁) = L(v₂) ⇔ L(v₁ − v₂) = 0. 즉 같은 결과를 내는 두 입력의 차는 영공간에 속한다. 영공간은 **행공간의 직교 여공간**(모든 행과 수직).
- 예: A = [[2,3,5],[−4,2,3]]의 영공간은 (−1, −26, 16)ᵀ이 만드는 직선. nullity 1, rank 2, 정의역 차원 3 → **차원 정리(rank-nullity)**: rank(A) + nullity(A) = n.
- 가역성(문서 서술이 아닌 추론): 영공간이 {0}뿐이면 서로 다른 입력은 서로 다른 출력을 내 일대일이고, 0이 아닌 벡터가 있으면 같은 출력을 내는 입력이 여럿이라 [역변환](#invertible-transformation)이 불가능하다.
- ML 연결(일반): 특징들이 선형 종속이면 영공간이 생겨 선형 회귀 해가 유일하지 않다 → [의사역행렬](#pseudoinverse)이 그중 최소 노름 해를 고른다.

## 그림으로 보기
```mermaid
flowchart LR
  X["입력 공간 3차원"] -->|"A"| Y["출력 공간 2차원"]
  N["영공간<br/>직선 방향"] -->|"A"| Z["0으로 사라짐"]
```

## 예시
```python
import numpy as np
from scipy.linalg import null_space
A = np.array([[2,3,5],[-4,2,3.]])
print(null_space(A))   # 방향 (-1,-26,16)을 정규화한 벡터
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 영공간(kernel) | 0으로 가는 입력들 |
| 값공간(image) | 나올 수 있는 출력들 |
| rank | 값공간의 차원 |

## 더 읽을거리
- [Kernel (linear algebra) — Wikipedia](https://en.wikipedia.org/wiki/Kernel_(linear_algebra)) — 정의·예·차원 정리.
