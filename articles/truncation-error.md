# 절단 오차

> 무한히 이어지는 식(테일러 급수 등)을 **유한 항에서 잘라** 근사할 때 생기는 오차. 컴퓨터의 반올림 오차와는 다른 종류다.

## 쉽게 말하면
π를 3.14로 쓰면 뒤의 자릿수를 "잘라낸" 만큼 틀린다. 계산기가 아무리 정확해도 이 오차는 남는다. 수학 공식을 근사식으로 바꾼 값이므로, 간격 h를 줄이면 줄어든다.

## 자세히
- **미분에서**: f′(x) ≈ (f(x+h) − f(x))/h 는 테일러 급수의 h² 이후 항을 버린 것이다. 전방 차분의 절단 오차는 O(h), [중심 차분](#central-vs-forward-difference)은 약 −f‴(c)h²/6 이라 O(h²)이다(Wikipedia, Numerical differentiation).
- **지역 vs 전역(ODE 풀이)**: 한 스텝에서 생기는 지역 절단 오차가 O(h^(p+1))이면 방법의 차수가 p이고, 스텝마다 쌓인 전역 오차는 보통 O(h^p)이다.
- **반올림 오차와의 줄다리기**: h를 줄이면 절단 오차는 줄지만, 비슷한 값끼리 빼고 작은 h로 나누므로 [반올림 오차](#floating-point-roundoff-step)가 커진다. 전방 차분의 총오차 ≈ h|f″|/2 + 2ε|f|/h → 최적 h ≈ √(기계 엡실론)·x. 이론상 중심 차분은 h ∝ ε^(1/3)(원문이 아닌 유도).
- **줄이는 법**: 더 높은 차수 공식, [리처드슨 외삽](#richardson-extrapolation), 또는 근사 자체를 피하는 [자동 미분](#automatic-differentiation-vs-numerical).
- **AI와의 연결**: [그래디언트 체크](#gradient-checking)의 ε 선택, 신경 ODE 같은 수치 적분 기반 모델의 스텝 크기 선택에 쓰인다.

## 그림으로 보기
```mermaid
flowchart LR
    T["정확한 식<br/>무한 급수"] -->|"항을 자름"| A["근사식"]
    A --> E["절단 오차<br/>h를 줄이면 감소"]
```

```mermaid
flowchart TD
    H["h 줄임"] --> TE["절단 오차 감소"]
    H --> RE["반올림 오차 증가"]
    TE --> OPT["합이 최소인<br/>최적 h"]
    RE --> OPT
```

## 예시
- f(x)=eˣ, x=0에서 전방 차분: h=0.1이면 값 1.0517(참값 1, 오차≈0.05 = h/2·f″), h=0.01이면 1.00502. h를 10배 줄이면 오차도 약 10배 준다(1차 수렴).
- 교육 포인트: "오차는 계산기 탓이 아니라 공식 탓일 수도 있다"는 구분을 보여 준다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 절단 오차 | 수식을 근사하며 생김. h가 크면 커짐 |
| [기계 엡실론](#machine-epsilon) 관련 반올림 오차 | 유한 자릿수 표현 때문. h가 작으면 커짐 |
| 모델 편향 | 모델이 현실을 단순화한 오차, 수치해석과 별개 |

## 더 읽을거리
- [Numerical differentiation (Wikipedia)](https://en.wikipedia.org/wiki/Numerical_differentiation) — 절단·반올림 오차, 최적 h.
- [Truncation error, numerical integration (Wikipedia)](https://en.wikipedia.org/wiki/Truncation_error_(numerical_integration)) — 지역·전역 절단 오차.
