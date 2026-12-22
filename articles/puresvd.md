# PureSVD

> 평점 행렬에서 **관측되지 않은 값을 0으로 채운 채** 절단 SVD(상위 k개 특이값)를 계산해 사용자·아이템 벡터를 얻는 단순한 추천 방법. 계산이 빠르고 튜닝할 것이 적다.

## 쉽게 말하면
빈칸을 0으로 채운 큰 표를 통째로 압축해 핵심 패턴 몇 개(k개)만 남기는 방식이다. 복잡한 반복 학습 없이 선형대수 한 번으로 끝난다.

## 자세히
(HybridSVD 논문, arXiv 1802.06398 초록 기준)
- **특징**: PureSVD는 **Lanczos 기반 최적화**, **더 간단한 하이퍼파라미터 조정**, **빠른 폴드인**(즉시 추천) 같은 장점을 갖는다고 HybridSVD 논문이 평가한다.
- **방식(일반 정의, 해석)**: 사용자×아이템 행렬 R(결측=0)을 R ≈ U_k Σ_k V_kᵀ로 분해하고 점수 = R V_k V_kᵀ(폴드인: 새 사용자 벡터를 V_k에 투영).
- **용도**: [HybridSVD](#hybridsvd)는 PureSVD를 확장해 사용자·아이템 부가 정보를 더하고 콜드스타트를 다룬다.
- **한계(해석)**: 결측=0 가정이라 "싫어함"과 "몰랐음"을 구분하지 못한다. 하지만 상위 N 추천 과제에서는 의외로 강한 기준선으로 쓰인다.
- 폴드인은 [신규 사용자 폴드인](#fold-in-new-user)과 같은 아이디어(다른 모델).

## 그림으로 보기
```mermaid
flowchart LR
    R["평점 행렬 (결측=0)"] --> S["절단 SVD (상위 k)"] --> V["아이템 요인 V_k"] --> P["점수 = R V_k V_kᵀ"]
```
```mermaid
flowchart TD
    N["새 사용자 벡터 r"] --> F["r V_k V_kᵀ"] --> Rec["즉시 추천 (폴드인)"]
```

## 예시
```python
from scipy.sparse.linalg import svds
U, s, Vt = svds(R_csr, k=50)            # Lanczos 계열
scores = R_csr[u] @ Vt.T @ Vt           # 사용자 u 점수
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PureSVD | 결측=0, 절단 SVD |
| 명시적 MF(SGD) | 관측만 손실 |
| [HybridSVD](#hybridsvd) | 부가 정보 추가 |

## 더 읽을거리
- [HybridSVD (arXiv 1802.06398)](https://arxiv.org/abs/1802.06398) — PureSVD의 장점과 확장.
