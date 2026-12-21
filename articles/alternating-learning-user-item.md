# 사용자·항목 번갈아 학습

> 사용자 벡터와 항목 벡터를 **동시에** 풀면 어렵지만, 한쪽을 고정하면 다른 쪽은 단순한 최소제곱 문제가 된다. 그래서 한쪽씩 번갈아 풀어 가는 방식(ALS)을 쓴다.

## 쉽게 말하면
두 사람이 함께 그림 퍼즐을 맞춘다. A가 조각 위치를 정하면 B가 거기에 맞춰 자기 조각을 최선으로 놓고, 그다음 B를 고정하고 A가 다시 맞춘다. 서로 번갈아 한 사람씩만 움직이면 매번 "한 사람의 최선"은 계산으로 바로 나오고, 반복할수록 전체가 맞아 든다.

## 자세히
- **문제 구조**: 평점 행렬 R을 사용자 행렬 U(M×k)와 항목 행렬 V(N×k)의 곱 UVᵀ로 근사한다. 손실은 U와 V 모두에 대해 곱으로 얽혀 있어 한꺼번에는 볼록이 아니다(이중 볼록 biconvex).
- **교대 풀이**(Ethan Rosenthal·mlmentorship 설명 정리):
  1. 항목 벡터 V를 고정하면 사용자 u의 손실은 정규화된 가중 최소제곱(릿지 회귀)이다. 닫힌 해: xᵤ = (Yᵀ C_u Y + λI)⁻¹ Yᵀ C_u pᵤ (Hu 외 암묵적 피드백 형태, C_u는 신뢰도 대각 행렬). 관측된 항목만 쓰는 명시적 평점 버전은 xᵤ = (V_oᵀV_o + λI)⁻¹ V_oᵀ rᵤ.
  2. 사용자 벡터 U를 고정하고 항목별로 같은 방식으로 푼다.
  3. 정해진 반복 횟수(`iterations`)까지 반복한다.
- **병렬성**: V를 고정하면 사용자끼리 변수를 공유하지 않으므로 사용자 벡터를 각각 따로 풀 수 있다("embarrassingly parallel"). 각 풀이는 k×k 선형 시스템이라 O(k³)이고, 학습률이 필요 없어 SGD보다 튜닝이 덜 까다롭다고 평가된다(글쓴이 의견).
- **수렴**: 전체 최솟값이 아니라 지역 최솟값에 수렴하지만, 반복마다 손실이 줄어든다.
- **직접 돌려 본 작은 실험**(5명×4개 항목 평점, k=2, λ=0.1, 관측 칸 RMSE): 1회 0.297 → 2회 0.114 → 5회 0.092 → 10회 0.061로 감소. 아주 작은 장난감 데이터라 일반화는 금물.

## 그림으로 보기
```mermaid
flowchart LR
    A["V 고정"] --> B["사용자별 최소제곱<br/>U 갱신"]
    B --> C["U 고정"]
    C --> D["항목별 최소제곱<br/>V 갱신"]
    D --> A
```
```mermaid
flowchart TD
    P["손실 L(U, V)"] --> Q["동시에 풀기: 비볼록, 어려움"]
    P --> R["한쪽 고정: 볼록, 닫힌 해"]
```

## 예시
```python
for it in range(10):
    for u in range(n_users):          # V 고정, 사용자별로
        Vo = V[observed[u]]
        U[u] = np.linalg.solve(Vo.T @ Vo + lam*np.eye(k), Vo.T @ R[u, observed[u]])
    for i in range(n_items):          # U 고정, 항목별로
        Uo = U[observed_by_item[i]]
        V[i] = np.linalg.solve(Uo.T @ Uo + lam*np.eye(k), Uo.T @ R[observed_by_item[i], i])
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 교대 최소제곱(ALS) | 한쪽씩 닫힌 해, 병렬 쉬움 |
| SGD | 평점 하나씩 두 벡터를 동시에 조금씩 갱신 |
| [제곱 손실의 한계](#squared-loss-limit) | 닫힌 해가 제곱 손실이라 가능 |

## 더 읽을거리
- [Implicit Matrix Factorization part 1 (Ethan Rosenthal)](https://www.ethanrosenthal.com/2016/10/19/implicit-mf-part-1/) — WRMF 손실과 교대 학습 설명.
- [Alternating least squares (mlmentorship)](https://mlmentorship.com/concepts/alternating-least-squares/) — 닫힌 해와 복잡도.
