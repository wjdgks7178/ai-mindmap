# LiSSA 추정기

> LiSSA(Linear time Stochastic Second-order Algorithm)는 **역헤시안-벡터 곱 H⁻¹v를 훈련 표본 하나씩 뽑아 가며 반복해서 추정**하는 방법이다. 헤시안의 역행렬을 테일러 급수(노이만 급수)로 전개하고, 매 반복마다 헤시안 전체 대신 표본 하나의 헤시안으로 바꿔 끼운다. Koh & Liang(2017)의 영향 함수에서 대규모 데이터에 쓰였다.

## 쉽게 말하면
거대한 방정식을 정확히 푸는 대신 "한 번에 한 사람에게 물어보고 답을 조금씩 고치는" 방식이다. 전 직원 설문(헤시안 전체)을 매번 돌리는 대신 무작위로 한 명씩 물어 가며 평균 의견에 가까워지게 만든다.

## 자세히
Koh & Liang, *Understanding Black-box Predictions via Influence Functions*(arXiv 1703.04730) 3절 "Stochastic estimation"을 직접 읽었다. 원 알고리즘은 Agarwal 외(2016).
- **아이디어**: H⁻¹는 테일러 급수 H⁻¹ = Σᵢ (I − H)ⁱ의 앞 j항으로 근사된다. 이 급수는 재귀식으로 쓸 수 있다: **H_j⁻¹ = I + (I − H)·H_{j−1}⁻¹**. j → ∞이면 H⁻¹로 수렴한다(전제: H가 I 이하가 되도록 손실을 축소해야 급수가 수렴. 필요하면 스케일을 하이퍼파라미터로 조절).
- **핵심 트릭**: 매 반복에서 H 전체를 쓰지 않고 **H의 불편 추정량**으로 대체한다. 훈련 표본 하나의 헤시안 ∇²L(z_i, θ̂)는 H의 불편 추정량이므로, 기댓값 E[H̃_j⁻¹] = H_j⁻¹ → H⁻¹.
- **절차**: ① 훈련 데이터에서 t개를 균일 무작위로 뽑는다(z_s1…z_st) ② H̃₀⁻¹v = v ③ **H̃_j⁻¹v = v + (I − ∇²L(z_sj, θ̂))·H̃_{j−1}⁻¹v** ④ H̃_t⁻¹v가 불편 추정치. t는 값이 안정될 만큼 크게, 분산을 줄이려 **r번 반복해 평균**한다.
- **헤시안-벡터 곱(HVP)**: 매 반복은 [∇²L(z_i)]v 한 번(O(p))이면 된다. 원래 Agarwal의 방법은 일반화 선형 모델에서만 O(p)였는데, 논문은 Pearlmutter(1994)의 일반 HVP 알고리즘으로 같은 복잡도를 얻는다.
- **비용**: 모든 훈련점의 영향 I_up,loss를 **O(np + rtp)** 에 계산. 실험에서 rt = O(n)이면 정확했다.
- **비교**: 켤레 기울기법(CG)은 매 반복이 훈련 데이터 n개 전체를 지나므로 느리다. LiSSA는 반복마다 점 하나만 본다. 논문은 LiSSA가 CG보다 "상당히 빠르다"고 보고한다.
- **검증(MNIST 로지스틱 회귀, n=55,000, p=7,840)**: r=10, t=5,000으로 하나 빼고 재학습(LOO)과 거의 일치했다. rt가 n보다 작아서 **모든 데이터를 한 번도 보지 않고도** 추정이 정확했다. **r=1도 작동**했다(노이즈는 크지만 가장 영향이 큰 점은 찾음).
- **안정성**: 각 반복에서 표본 하나 대신 **미니배치**를 쓰면 안정적이다. 비볼록 모델에서 헤시안이 음의 고유값을 가지면 감쇠 항 λ를 더해 볼록 이차 근사를 쓴다.
- **한계(제안)**: 수렴 조건(스케일), 분산, 비볼록 모델에서의 근사 품질이 이슈다. 대형 모델에서는 이후 연구들이 근사를 더 거칠게 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  V["벡터 v"] --> I["H̃₀⁻¹v = v"]
  I --> R["표본 z_sj 뽑기"]
  R --> U["H̃_j⁻¹v = v + (I − 표본 헤시안)·H̃_{j−1}⁻¹v"]
  U --> Q{"t회 도달?"}
  Q -->|"아니오"| R
  Q -->|"예"| A["r번 반복 평균 = H⁻¹v 추정"]
```
```mermaid
flowchart TD
  CG["CG: 반복마다 데이터 n개 전체"] --> S1["느림"]
  L["LiSSA: 반복마다 표본 1개"] --> S2["빠름, 불편 추정"]
```

## 예시
```python
# 개념 코드: LiSSA로 H^{-1} v 추정 (scale로 수렴 보장)
def lissa(v, hvp_fn, samples, t=5000, r=10, scale=10.0, damping=0.01):
    estimates = []
    for _ in range(r):
        cur = v.clone()
        for _ in range(t):
            z = random.choice(samples)
            hv = hvp_fn(z, cur) + damping * cur
            cur = v + cur - hv / scale     # (I - H/scale) cur + v
        estimates.append(cur / scale)
    return sum(estimates) / r
```
- 교육 활용: 2×2 행렬로 급수 Σ(I−H)ⁱ가 H⁻¹로 수렴하는 과정을 손으로 계산해 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| LiSSA | 표본 1개씩 쓰는 확률적 H⁻¹v 추정 |
| 켤레 기울기법(CG) | 매 반복 전체 데이터, 정확하지만 느림 |
| [헤시안-벡터 곱](#hessian-vector-product) | 두 방법 모두의 기본 연산 |
| 영향 함수 | 이 추정을 사용해 훈련점 영향을 계산 |

## 더 읽을거리
- [Understanding Black-box Predictions via Influence Functions (arXiv 1703.04730)](https://arxiv.org/abs/1703.04730) — 3절 Stochastic estimation, 4.1 검증(PDF 직접 읽음).
