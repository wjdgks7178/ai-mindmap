# 논리 게이트 AND OR XOR

> 0과 1 입력을 받아 규칙에 따라 0 또는 1을 내는 가장 기본적인 논리 회로. AND·OR·NOT·XOR·NAND가 대표적이다.

## 쉽게 말하면
스위치 두 개로 전구를 켜는 규칙이다. AND는 둘 다 켜야 불이 들어오고, OR는 하나만 켜도 들어오고, XOR는 둘이 서로 다를 때만 들어온다. 신경망의 가장 작은 시험문제(XOR)가 여기서 나온다.

## 자세히
(Wikipedia 「Logic gate」 기준)
| A | B | AND | OR | XOR | NAND |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 |
- **NOT**: 단일 입력을 뒤집는다(0→1, 1→0).
- **XOR(배타적 논리합)**: 문서의 표현으로 "두 입력 XOR의 출력은 두 입력 값이 서로 다를 때만 참."
- **NAND의 보편성**: NAND만으로(또는 NOR만으로) 다른 모든 게이트를 만들 수 있다. Sheffer가 1913년 첫 증명을 발표해 NAND를 Sheffer 스트로크라고도 한다. 예: NOT = NAND(A, A), AND = NAND(NAND(A,B), NAND(A,B)), OR = NAND(NAND(A,A), NAND(B,B)).
- **회로에서의 쓰임**: 게이트를 이어 붙여 멀티플렉서, 레지스터, 산술논리장치, 메모리를 만든다. 완전한 마이크로프로세서는 1억 개 넘는 게이트를 가질 수 있다.
- **신경망과의 연결**: AND·OR는 [선형 분리 가능](#linear-separability)해 단층 퍼셉트론으로 되지만, XOR는 안 된다([XOR 문제](#xor-problem)). 그래서 [다층 퍼셉트론](#multilayer-perceptron)이 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
    A["A"] --> G["XOR 게이트"]
    B["B"] --> G
    G --> O["A와 B가 다를 때만 1"]
```

```mermaid
flowchart TB
    N["NAND"] --> NOT["NOT"]
    N --> AND["AND"]
    N --> OR["OR"]
```

## 예시
- 교육: 위 진리표를 직접 채우고, 점 네 개를 평면에 찍어 AND·OR·XOR 각각 직선으로 가를 수 있는지 시도.
- 연결: "회로 1억 개가 모여 컴퓨터가 된다" → "뉴런 수십억 개가 모여 모델이 된다" 비유.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| OR | 하나라도 1이면 1 |
| XOR | 서로 다를 때만 1 |
| NAND | AND의 반대. 모든 게이트의 재료 |

## 더 읽을거리
- [Logic gate (Wikipedia)](https://en.wikipedia.org/wiki/Logic_gate) — 진리표·NAND 보편성.
