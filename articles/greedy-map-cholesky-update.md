# 촐레스키 점진 갱신 탐욕 MAP

> DPP의 탐욕 MAP 추론은 매 단계 logdet를 다시 계산하면 너무 느리다. **촐레스키 인수를 한 행씩 점진적으로 갱신**하면 각 후보의 "한계 이득"을 d_i²로 바로 얻어, N개를 고르는 데 O(N²·M)만 든다(Chen·Zhang·Zhou, NeurIPS 2018).

## 쉽게 말하면
팀을 한 명씩 뽑을 때마다 "기존 팀과 얼마나 겹치지 않는지"를 처음부터 다시 계산하면 느리다. 이미 계산한 정보(촐레스키 인수)를 재활용하면, 새 사람을 뽑을 때 각 후보의 "새로운 기여 크기"를 한 줄 갱신만으로 알 수 있다. 서로 비슷한 사람은 이미 뽑힌 사람들이 설명해 버려 기여가 거의 0이 된다.

## 자세히
(Chen·Zhang·Zhou, "Fast Greedy MAP Inference for Determinantal Point Process to Improve Recommendation Diversity", arXiv 1709.05135 — PDF를 변환해 읽음)
- **탐욕 규칙(식 1)**: j = argmax_{i∈Z∖Y_g} [log det(L_{Y_g∪{i}}) − log det(L_{Y_g})].
- **촐레스키 점진 갱신(식 2~5)**: L_{Y_g} = VVᵀ(V 하삼각)일 때 새 항목 i를 붙인 행렬의 인수는 [[V,0],[c_i,d_i]]. 여기서 **Vc_iᵀ = L_{Y_g,i}**(식 3), **d_i² = L_ii − ‖c_i‖²**(식 4)이고 **det(L_{Y_g∪{i}}) = det(L_{Y_g})·d_i²**(식 5). 따라서 식 1은 **argmax_i log(d_i²)**와 같다. 즉 각 후보의 한계 이득은 d_i²이고 이는 "이미 고른 항목들이 설명하지 못하는 부분의 크기"다.
- **복잡도**: 고정 크기 갱신 비용으로 N개 선택 시 **O(N²M)**(M=후보 수). 비제약(전체)에서는 O(M³). 기존 탐욕 구현은 O(M⁴), Han 외의 근사는 O(M³)이라고 논문은 정리한다. 추가 공간은 c_i, d_i를 위해 O(NM)(비제약 시 O(M²)).
- **슬라이딩 윈도 확장**: 반발(다양성)이 **결과 시퀀스에서 가까운 w개 항목 사이에만** 필요한 상황(피드를 스크롤할 때)에 맞춰 윈도 크기 w<N에서 **O(wNM)**으로 줄인다.
- **관련도-다양성 결합(식 ~364)**: log P(R_u) ∝ θ·Σ r_{u,i} + (1−θ)·log det(S_{R_u}), θ∈[0,1]. 이는 L′ = Diag(exp(αr_u))·S·Diag(exp(αr_u)), α = θ/(2(1−θ))인 DPP다. 한계 이득은 θ·r_{u,i} + (1−θ)·(log det(S_{R_u∪{i}}) − log det(S_{R_u})).
- **결과(저자 주장)**: 공개 데이터와 **온라인 A/B**에서 기존 경쟁 방법보다 훨씬 빠르고 더 나은 관련도-다양성 트레이드오프를 보인다고 한다. 구체 수치는 읽지 않았다.
- **θ 방향**: θ=1이면 순수 관련도, θ가 작을수록 다양성을 강조 — 규약 확인이 필요하다([λ 규약 확인](#lambda-convention-mmr)).

## 그림으로 보기
```mermaid
flowchart LR
    C["후보 i: c_i, d_i² 유지"] --> P["argmax d_i² (+ θ·관련도)"]
    P --> A["j 선택 · Y에 추가"]
    A --> U["모든 후보의 c_i, d_i² 한 단계 갱신"]
    U --> P
```
```mermaid
flowchart TD
    S["비슷한 후보"] --> S1["이미 고른 항목이 설명 → d_i² ≈ 0"]
    D["새로운 후보"] --> D1["d_i² 큼 → 선택"]
```

## 예시
```python
import numpy as np
def greedy_dpp(L, N):                # L: (M,M) 커널
    M = len(L); c = np.zeros((N, M)); d2 = np.diag(L).copy(); Y = []
    for t in range(N):
        j = int(np.argmax(d2)); Y.append(j)
        dj = np.sqrt(d2[j]); e = (L[j] - c[:t].T @ c[:t, j]) / dj if t else L[j]/dj
        c[t] = e; d2 = d2 - e**2; d2[j] = -np.inf
    return Y
```
(논문 알고리즘 1의 아이디어를 단순화한 구현 예. 수치 안정성 처리는 생략했다.)

## 헷갈리는 것과 비교
| 개념 | 비용 |
|---|---|
| 매번 logdet 재계산 | O(M⁴) |
| 근사(Han 외) | O(M³) |
| 촐레스키 점진 갱신 | O(N²M) |
| 슬라이딩 윈도 | O(wNM) |
| [행렬식과 부피](#determinant-as-volume) | d_i²가 부피 증가분이라는 해석 |

## 더 읽을거리
- [Fast Greedy MAP Inference for Determinantal Point Process to Improve Recommendation Diversity (arXiv 1709.05135)](https://arxiv.org/pdf/1709.05135) — 직접 읽은 원문.
