# NAND 보편성

> **NAND 게이트 하나만으로 모든 논리 회로를 만들 수 있다**는 성질(기능적 완전성). 1913년 Sheffer가 증명. 신경망에서는 "뉴런 몇 개를 쌓으면 어떤 논리 함수도 표현된다"는 직관과 이어진다.

## 쉽게 말하면
레고 블록 한 종류만 있어도 못 만들 것이 없다는 말이다. NAND 블록만 충분히 쌓으면 NOT, AND, OR, XOR 같은 모든 논리를 흉내 낼 수 있다.

## 자세히
(Wikipedia "NAND logic", 2026-12-16 확인.)
- Henry M. Sheffer가 1913년에 증명했다고 위키가 밝힌다.
- 만들기: **NOT** = A NAND A. **AND** = (A NAND B) NAND (A NAND B). **OR** = (A NAND A) NAND (B NAND B)(드모르간 법칙). **XOR**은 NAND 4개(지연은 NAND 하나의 3배). **XNOR**은 5개 등.
- NOR도 같은 성질을 가진 보편 게이트.
- 신경망과의 연결(일반 설명): 퍼셉트론 하나는 AND·OR·NAND를 만들 수 있지만 XOR은 못 한다. 그런데 NAND만으로 XOR을 만들 수 있다는 사실은 **여러 층의 퍼셉트론을 쌓으면 XOR을 포함한 모든 논리 함수가 가능**하다는 이론적 안심을 준다. 위키 문서가 이 연결을 직접 언급하지는 않는다.
- 역사 교육 포인트: 단층 퍼셉트론의 한계(XOR)가 "다층이면 해결"로 이어지는 흐름을 보여 주는 예.

## 그림으로 보기
```mermaid
flowchart LR
  A["A"] --> N1["NAND"]
  B["B"] --> N1
  N1 --> N2["NAND 두 입력을 묶음"]
  N2 --> AND["A AND B"]
```
```mermaid
flowchart TD
  X["NAND 한 종류"] --> NOT["NOT"]
  X --> AND["AND"]
  X --> OR["OR"]
  X --> XOR["XOR 4개"]
```

## 예시
- 파이썬으로 확인: `nand=lambda a,b: not(a and b)`; `NOT=lambda a: nand(a,a)`; `AND=lambda a,b: NOT(nand(a,b))`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NAND | AND의 부정, 보편 게이트 |
| XOR | 입력이 다를 때만 1, 단층 퍼셉트론 불가 |
| 기능적 완전성 | 한 종류 연산으로 모든 함수 표현 |

## 더 읽을거리
- [NAND logic (Wikipedia)](https://en.wikipedia.org/wiki/NAND_logic) — NAND로 다른 게이트 만들기.
