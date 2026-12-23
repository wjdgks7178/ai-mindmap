# 혁신 알고리즘 (Innovations Algorithm)

> 영평균 시계열의 **한 단계 예측**을 "직전까지의 관측"이 아니라 **서로 상관이 없는 과거의 예측 오차(혁신)**들의 선형 결합으로 재귀적으로 계산하는 알고리즘. MA 모형에 잘 맞고, MA 계수의 초기 추정과 우도 계산에 쓰인다. Brockwell & Davis(1991).

## 쉽게 말하면
시험 점수를 예측할 때 "지난 10번의 점수"를 쓰는 대신, 매번 **"예상보다 얼마나 빗나갔는가(놀라움)"**만 모아 둔다. 놀라움들은 서로 겹치는 정보가 없어서(상관 없음) 예측식이 깔끔해진다. 이 알고리즘은 그 놀라움들에 붙는 가중치와 오차 크기를 순서대로 계산한다.

## 자세히
(Davis의 Columbia 강의 슬라이드 11~12쪽에서 알고리즘 식을 열어 확인, 파이썬 구현으로 직접 검산, statsmodels 문서 확인)
- **정의**: 평균 0인 시계열의 공분산 κ(i,j)가 주어지면 한 단계 예측은 X̂_{t+1} = θ_{t1}(X_t − X̂_t) + … + θ_{tt}(X_1 − X̂_1). 계수와 예측 오차 분산 v_t는 다음 재귀식으로 구한다.
  - v₀ = κ(1,1)
  - θ_{t,t−k} = [κ(t+1, k+1) − Σ_{j=0}^{k−1} θ_{k,k−j} θ_{t,t−j} v_j] / v_k  (k = 0,…,t−1)
  - v_t = κ(t+1, t+1) − Σ_{j=0}^{t−1} θ²_{t,t−j} v_j
- **Durbin-Levinson과의 차이**: D-L은 예측을 **이전 관측 X₁..X_t**로 표현하고, 혁신 알고리즘은 **서로 상관 없는 혁신**으로 표현한다. 비정상 시계열에도 쓸 수 있다(검색 요약).
- **MA(q)에서의 특성**(슬라이드 서술): MA(q) 과정이면 θ_{t,j}는 j > q에서 0이라 **최근 q개 혁신만** 필요하다. AR(p)은 D-L에서 계수가 (φ₁..φ_p, 0, …)이 된다. ARMA는 MA 부분에만 혁신 알고리즘을 적용하면 된다.
- **직접 구현 검산**: MA(1) θ=0.5, σ²=1에서 자기공분산 γ(0)=1.25, γ(1)=0.5로 돌리면 v_n = 1.25, 1.05, 1.0119, 1.0029, 1.0007, 1.0002, 1.0, … 로 **σ²=1에 수렴**하고 θ_{n,1}은 0.4, 0.4762, 0.4941, 0.4985, 0.4996, 0.4999, 0.5 … 로 **θ=0.5에 수렴**한다. 즉 혁신 알고리즘의 계수가 MA 계수의 추정값이 된다.
- **쓰임**: ① MA 계수의 초기 추정 ② 가우시안 우도 계산(한 단계 예측 오차와 분산으로) ③ statsmodels의 arma_innovations는 ARMA 모형에서 한 단계 예측 오차(혁신)와 각 MSE를 계산한다(문서 확인).
- **가역성과의 관계(해석)**: 가역한 MA에서 v_t → σ², θ_{t,1} → θ로 수렴한다. 비가역 표현은 수렴 지점이 다른 쪽이므로([비가역 MA와 식별](#non-invertible-ma-identifiability)) 추정 때 가역해로 간다.

## 그림으로 보기
```mermaid
flowchart LR
    G["자기공분산 κ"] --> R["재귀 계산"]
    R --> T["θ_(t,j) 계수"]
    R --> V["예측 오차 분산 v_t"]
    T & V --> P["X̂ = Σ θ × 과거 혁신"]
```
```mermaid
flowchart TD
    A["시점 t의 관측 X_t"] --> B["혁신 = X_t − X̂_t"]
    B --> C["다음 예측에 가중치 θ로 반영"]
    C --> A
```

## 예시
```python
def innovations(gamma, N):
    v = [gamma(0, 0)]; th = {}
    for n in range(1, N + 1):
        th[n] = {}
        for k in range(n):
            s = gamma(n, k) - sum(th[k][k-j] * th[n][n-j] * v[j] for j in range(k))
            th[n][n-k] = s / v[k]
        v.append(gamma(n, n) - sum(th[n][n-j]**2 * v[j] for j in range(n)))
    return th, v
# MA(1) θ=0.5: γ(0)=1.25, γ(1)=0.5, 그 밖 0 → th[n][1] → 0.5, v → 1.0
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 혁신 알고리즘 | 예측을 과거 혁신으로 표현, MA에 적합 |
| Durbin-Levinson | 예측을 과거 관측으로 표현, AR에 적합 |
| 혁신(innovation) | 한 단계 예측 오차 |
| [MA(1) 가중치 감쇠](#ma1-weights-decay) | 관측으로 오차를 복원하는 반대 방향의 표현 |

## 더 읽을거리
- [The Innovations Algorithm and Parameter Driven Models (R. Davis 슬라이드)](https://sites.stat.columbia.edu/rdavis/lectures/Durbin2_02.pdf) — 정의와 재귀식(열어 확인).
- [statsmodels arma_innovations](https://www.statsmodels.org/stable/generated/statsmodels.tsa.innovations.arma_innovations.arma_innovations.html) — 구현 함수 설명(열어 확인).
