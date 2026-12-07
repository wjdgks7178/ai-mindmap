# 내적 하드웨어

> 두 벡터의 내적(대응 원소끼리 곱해 모두 더함)을 FMA·MAC를 줄줄이 이어 빠르게 계산하도록 만든 하드웨어와 명령.

## 쉽게 말하면
영수증 합계를 구할 때 "단가×수량"을 하나씩 계산기에 치고 더하는 대신, 계산기 한 대가 곱하면서 합계에 바로 더해 가는 것이다. 이 동작을 한 칸이 아니라 여러 칸 한꺼번에 하면 내적이 한 번에 나온다.

## 자세히
- **분해**: n개 원소의 내적 = n번의 "합계 ← 합계 + a·b". 이게 곧 [FMA](#fused-multiply-add) 연쇄다.
- **정확도**: FMA는 한 번 반올림이라 곱셈+덧셈 분리보다 대체로 더 정확하다(Wikipedia MAC 문서). 자세한 규칙은 [IEEE 754 반올림](#ieee-754-rounding).
- **융합 명령**(같은 문서): 일부 기계는 여러 연산을 한 단계로 묶어, 128비트 SIMD 레지스터에서 4원소 내적을 단일 사이클 처리량으로 수행한다.
- **하드웨어 지원 연표**(같은 문서): IBM POWER1(1990)이 FMA 도입, ARM Cortex-M4F(2010), AMD Bulldozer(2011, FMA4), Intel Haswell(2013, FMA3), Nvidia Fermi(2010) 이후 GPU.
- **AI 가속기**: 신경망 가속기는 [MAC 유닛](#mac-unit)을 수만 개 깔아 행렬 곱을 내적의 묶음으로 처리한다. TPU v1은 8비트 MAC 65,536개를 갖는다(arXiv 1704.04760).
- **사용처**: 내적·행렬 곱·다항식 평가·합성곱·신경망·소프트웨어 나눗셈과 제곱근(Wikipedia).
- 실제 처리량은 메모리 대역폭에 막히는 경우가 많다(일반적 설명).

## 그림으로 보기
```mermaid
flowchart LR
    A["a1×b1"] --> S1["누적"] --> S2["+ a2×b2"] --> S3["+ a3×b3"] --> R["내적 결과"]
```

```mermaid
flowchart TB
    V["벡터 레지스터<br/>4원소"] --> U["융합 내적 명령"]
    U --> O["1사이클 처리량"]
```

## 예시
- 임베딩 유사도 검색의 코사인 유사도는 내적이 핵심 연산이라 이 명령의 수혜를 받는다.
- 행렬 곱 C = A·B의 각 원소는 A의 행과 B의 열의 내적.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 내적 | 벡터 대응 곱의 합이라는 수학 연산 |
| 융합 내적 명령 | 이를 한 번에 처리하는 하드웨어 기능 |
| 행렬 곱 | 내적의 모음 |
| [FMA](#fused-multiply-add) | 내적의 한 스텝 |

## 더 읽을거리
- [Multiply–accumulate operation (Wikipedia)](https://en.wikipedia.org/wiki/Multiply%E2%80%93accumulate_operation) — FMA 연표·내적 명령
- [In-Datacenter Performance Analysis of a TPU](https://arxiv.org/abs/1704.04760) — MAC 대규모 배열
