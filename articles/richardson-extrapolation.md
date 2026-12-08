# 리처드슨 외삽

> 스텝 크기가 다른 두 근삿값을 **가중 결합해 오차의 가장 큰 항을 소거**, 같은 계산 재료로 더 높은 차수의 정확도를 얻는 기법.

## 쉽게 말하면
저울 두 대가 각각 "항상 조금 무겁게" 재는데 한 대는 오차가 2배라는 걸 안다면, 둘의 결과를 적절히 섞어 그 체계적 오차를 지울 수 있다. 오차가 어떤 모양인지 알면, 틀린 값 두 개로 더 맞는 값을 만든다.

## 자세히
- **전제**: 근삿값 A(h)의 오차가 A* + a₀h^k₀ + a₁h^k₁ + … 처럼 h의 거듭제곱 급수로 전개될 때.
- **공식**(Wikipedia): 스텝을 h와 h/t로 계산해 A₁(h) = (t^k₀·A(h/t) − A(h)) / (t^k₀ − 1). a₀ 항이 사라져 오차가 O(h^k₁)로 줄어든다. 반복하면 항을 계속 제거할 수 있다.
- **[중심 차분](#central-vs-forward-difference)에 적용**: 오차가 h²·c + h⁴·… 꼴이므로 t=2, k₀=2: R = (4D(h/2) − D(h)) / 3 → O(h⁴).
- **유명한 응용**: 사다리꼴 공식에 적용한 Romberg 적분, ODE의 Bulirsch–Stoer 알고리즘. 1911년 Lewis Fry Richardson의 유한 차분 논문이 기원이며, 비슷한 발상을 17세기 Huygens가 π 계산에 썼다.
- **한계**: 오차 급수의 형태(차수 k)를 알아야 하고, h가 너무 작으면 [반올림 오차](#floating-point-roundoff-step)가 이득을 갉아먹는다. 고차에서 [절단 오차](#truncation-error)는 줄어도 잡음 증폭은 남는다.
- **AI 맥락**: 신경 ODE·물리 시뮬레이션처럼 수치 적분을 쓰는 모델의 정확도 점검, 수치 [그래디언트 체크](#gradient-checking)의 정확도 향상. [자동 미분](#automatic-differentiation-vs-numerical)이 가능하면 대개 필요 없다.

## 그림으로 보기
```mermaid
flowchart LR
    A1["D(h): 오차 c·h²"] --> C["가중 결합<br/>(4·D(h/2) − D(h)) / 3"]
    A2["D(h/2): 오차 c·h²/4"] --> C
    C --> R["오차 O(h⁴)"]
```

```mermaid
flowchart TD
    T["오차 = a₀h² + a₁h⁴ + ..."] --> K["a₀ 항 소거"]
    K --> N["남은 최대항 a₁h⁴"]
    N --> K2["반복하면 a₁도 소거"]
```

## 예시
f(x)=eˣ, x=0, 참값 1 (직접 계산).
- D(0.1)=1.0016675, D(0.05)=1.0004167 (오차 약 1.7e-3, 4.2e-4)
- (4·1.0004167 − 1.0016675)/3 = 0.9999998 → 오차 약 2e-7로 3자리 이상 향상.
- 교육 포인트: "같은 계산 결과 두 개를 섞기만 했는데 정확해졌다"는 점이 직관적이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 리처드슨 외삽 | 서로 다른 h의 결과를 결합해 오차항 제거 |
| 단순 평균 | 오차 구조를 쓰지 않음, 개선 보장 없음 |
| [자동 미분](#automatic-differentiation-vs-numerical) | 근사가 아니라 정확한 기울기 |

## 더 읽을거리
- [Richardson extrapolation (Wikipedia)](https://en.wikipedia.org/wiki/Richardson_extrapolation) — 공식 유도, Romberg·Bulirsch–Stoer, 역사.
