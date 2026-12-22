# 촐레스키 분해

> 대칭 양정치 행렬 A를 **A = L·Lᵀ**(L은 하삼각 행렬)로 쪼개는 분해. 선형 시스템 풀이와 상관 구조 주입에 쓴다.

## 쉽게 말하면
복잡한 대칭 행렬을 "삼각형 모양의 제곱근" 하나로 바꾸는 일이다. 삼각형 행렬은 방정식을 위에서 아래로 차근차근 풀 수 있어 계산이 쉽다.

## 자세히
(Wikipedia "Cholesky decomposition" 기준)
- **정의**: 대칭 양정치 A = LLᵀ, L은 대각 원소가 양수인 하삼각 행렬. 대각이 양수이면 **유일**하다.
- **선형 시스템 Ax=b**: ① A=LLᵀ ② Ly=b를 전진 대입 ③ Lᵀx=y를 후진 대입. 피벗팅 없이 수치적으로 안정.
- **비용**: 약 (1/3)n³ 부동소수점 연산으로 LU(약 2n³/3)의 절반.
- **응용**: 정규방정식으로 푸는 선형 최소제곱, 최적화, 상관된 변수의 몬테카를로 시뮬레이션, 칼만 필터, 역행렬.
- **추천과의 연결(해석)**: 릿지형 최소제곱의 (XᵀX+λI)는 대칭 양정치이므로 Cholesky로 푸는 것이 표준이다([릿지 회귀의 닫힌 해](#ridge-regression-closed-form)). [HybridSVD](#hybridsvd)는 유사도 행렬을 분해해 잠재 공간에 구조를 주는 데 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    A["A (대칭 양정치)"] --> L["A = L Lᵀ"] --> F["Ly=b 전진 대입"] --> B["Lᵀx=y 후진 대입"] --> X["x"]
```
```mermaid
flowchart TD
    C["LU: 2n³/3"] --- D["Cholesky: n³/3 (절반)"]
```

## 예시
```python
import numpy as np
from scipy.linalg import cho_factor, cho_solve
c, low = cho_factor(X.T @ X + lam*np.eye(X.shape[1]))
beta = cho_solve((c, low), X.T @ y)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Cholesky | 대칭 양정치 전용, 빠름 |
| LU | 일반 정방행렬 |
| QR | 최소제곱의 안정적 대안 |

## 더 읽을거리
- [Cholesky decomposition (Wikipedia)](https://en.wikipedia.org/wiki/Cholesky_decomposition) — 정의·비용·응용.
