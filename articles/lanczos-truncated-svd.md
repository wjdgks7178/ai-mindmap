# Lanczos 절단 SVD

> 거대한 희소 행렬 A에서 **상위 k개 특이값·특이벡터만** 골라 구하는 반복 알고리즘. 행렬×벡터 곱만 반복해 작은 이중대각 행렬 T를 만들고, T의 특이값으로 A의 극단 특이값을 근사한다.

## 쉽게 말하면
수만 명의 사용자×수만 개 항목 평점표 전체를 분해하는 건 너무 크다. 그런데 추천에는 "가장 큰 패턴 100개"만 있으면 된다. Lanczos는 표 전체를 펼치지 않고, 표에 "벡터 하나를 곱해 보는" 질문만 되풀이해 가장 큰 패턴을 점점 선명하게 찾아내는 방법이다. 소리굽쇠를 두드려 가장 큰 공명 주파수만 찾는 것과 비슷하다.

## 자세히
(arXiv 2405.18966 svds-C 논문 본문 확인)
- **목표**: A ≈ U_k Σ_k V_kᵀ (k개 특이 삼중쌍). PureSVD, [HybridSVD](#hybridsvd) 같은 SVD 기반 추천이 쓰는 핵심 연산이다.
- **알고리즘**: 임의의 단위 벡터 v₁에서 시작해 u₁ = Av₁, 이어서 v_{i+1} = Aᵀu_i − α_i v_i, u_{i+1} = Av_{i+1} − β_i u_i를 정규화하며 반복한다. 결과는 직교 U, V와 이중대각 행렬 T (A ≈ U T Vᵀ). T의 특이값이 A의 극단 특이값에 수렴한다.
- **비용**: 반복당 A와 Aᵀ 곱 각 1회, 즉 희소 행렬이면 약 2·nnz(A) 연산. 희소일 땐 메모리 대역폭이 병목.
- **재직교화**: 반올림 오차로 직교성이 깨지므로 새 벡터에서 기존 기저 성분을 빼 준다(논문은 full re-orthogonalization).
- **재시작(restart)**: 부분공간 크기 t = max(15, 3k). T의 SVD로 상대 잔차 |β_t·û_j(t)|/σ̂_j가 허용오차(논문 10⁻¹⁰) 이하인지 보고, 아니면 앞 k개 Ritz 벡터만 남겨 다시 시작한다. 재시작 횟수 상한 r=10으로 메모리를 제한한다.
- **SciPy**: `scipy.sparse.linalg.svds`의 기본 솔버는 ARPACK이며 Gram 행렬(AᵀA 또는 AAᵀ)에 고유값 해법을 적용하는 방식이라고 검색 결과의 문서 요약에 나온다(직접 열람 실패, 503). PROPACK 선택지가 있다. k는 1 ≤ k ≤ min(M,N)−1.
- **성능(주장 아닌 논문 측정)**: 4만×4만, 행당 비영 약 5개, k=100에서 다중 스레드 C 구현 svds-C가 svds보다 평균 2.0배(1스레드)~4.7배(16스레드, Intel) 빨랐고 메모리는 대체로 절반.

## 그림으로 보기
```mermaid
flowchart LR
    A["희소 행렬 A"] --> L["A·v 와 Aᵀ·u 반복"]
    L --> T["작은 이중대각 T"]
    T --> S["T의 SVD"]
    S --> R{"잔차 ≤ tol?"}
    R -- 아니오 --> K["상위 k개로 재시작"] --> L
    R -- 예 --> O["A의 상위 k개 특이쌍"]
```
```mermaid
flowchart TD
    F["전체 SVD<br/>O(mn·min) 비쌈"] -.대신.-> P["Lanczos<br/>반복당 2·nnz"]
```

## 예시
```python
from scipy.sparse.linalg import svds
U, s, Vt = svds(R, k=100)   # R: 사용자×항목 희소 행렬(csr)
# 추천 점수: R_user @ Vt.T @ Vt  (PureSVD 방식)
```
k를 키우면 정밀해지지만 시간·메모리가 늘어난다. 보통 k는 수십~수백에서 검증 지표로 고른다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 전체 SVD | 모든 특이값. 큰 행렬엔 비현실적 |
| Lanczos 절단 SVD | 상위 k개만, 행렬 곱 반복 |
| 랜덤화 SVD | 무작위 투영으로 근사. 빠르지만 정확도는 반복·oversampling에 의존 |
| [HybridSVD](#hybridsvd) | SVD 앞뒤로 촐레스키 변환을 끼운 변형. 내부 SVD에 Lanczos를 그대로 씀 |

## 더 읽을거리
- [svds-C: A Multi-Thread C Code for Computing Truncated SVD (arXiv 2405.18966)](https://arxiv.org/html/2405.18966v1) — 본문 확인, 알고리즘·수치의 출처.
- [scipy.sparse.linalg.svds 문서](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.svds.html) — 열람 시 503, 검색 요약으로만 확인.
