# SIMD 명령

> SIMD(Single Instruction, Multiple Data)는 **한 명령으로 여러 데이터에 같은 연산을 동시에** 적용하는 CPU 기능이다. 넓은 레지스터 하나에 숫자 여러 개를 담고 한꺼번에 더하거나 곱한다. 내적·행렬 곱·이미지 처리 같은 반복 연산의 기본 가속 수단이다.

## 쉽게 말하면
도장 한 개로 서류를 한 장씩 찍는 대신, 도장 4개가 붙은 판으로 서류 4장을 한 번에 찍는 것이다. 찍는 동작(명령)은 한 번인데 처리되는 서류(데이터)는 여러 장이다. 단, 모든 서류에 똑같은 도장을 찍어야 한다는 제약이 있다.

## 자세히
- **분류**: Flynn의 병렬 처리 분류에서 "같은 연산을 여러 데이터에" 적용하는 데이터 수준 병렬성이다. 여러 스레드로 나누는 동시성과는 다르다(위키백과).
- **역사**(위키백과): 1958 TX-2(레지스터 안 SIMD의 효시), 1972 ILLIAC IV, 1996 Intel MMX(데스크톱 x86에 널리 보급된 첫 SIMD), 1999 SSE·AltiVec, 이후 AVX·AVX2·AVX-512, ARM NEON·SVE. 초기 소규모 SIMD는 64·128비트, AVX-512는 한 명령에 512비트를 처리한다.
- **레지스터 폭과 원소 수**: 512비트 레지스터에 8비트 정수를 담으면 64개, 32비트 float은 16개를 한 번에 처리할 수 있다(폭÷원소 크기, 계산 예). 이 점이 [저정밀 추론](#low-precision-inference)에서 INT8이 빠른 이유 중 하나다.
- **이득**: 이미지 대비 조정, 오디오 볼륨, 4성분 3D 벡터 연산 등에 잘 맞는다. 이론상 8비트 연산 4개를 한 번에 곱하면 최대 4배 빨라진다.
- **단점**: 코드 길이가 늘고, 초기 SIMD는 부동소수점 레지스터를 재사용해 문맥 전환이 느렸다. 컴파일러 지원이 약해 어셈블리를 써야 했고, 명령어 집합이 파편화되어 이식성이 나쁘다(3DNow! vs SSE). 완화책으로 범용 SIMD 자료형, 다중 버전 함수, 실행 시 분기(run-time dispatch)가 있다.
- **자동 벡터화**: LLVM·GCC·인텔 컴파일러가 루프를 자동으로 SIMD로 바꾸며 `-O3`, `-ftree-vectorize` 등으로 켠다. OpenMP 4.0+의 `#pragma omp simd`로 힌트를 줄 수 있다.
- **GPU와의 관계**: 일부 GPU(AMD TeraScale·RDNA·CDNA)는 SIMD 기반에 SIMT 층을 더한 구조이고, NVIDIA CUDA는 스칼라 코어 + SIMT다. 크레이-1 같은 벡터 프로세서는 벡터 길이 명령이 있어 SIMD와 구분된다.
- **내적과의 연결**: 한 명령으로 여러 곱셈·누산을 처리하는 것이 [내적 하드웨어](#dot-product-hardware)의 기본이다.

## 그림으로 보기
```mermaid
flowchart LR
    R1["레지스터 A<br/>a1 a2 a3 a4"] --> OP["한 명령: 곱셈"]
    R2["레지스터 B<br/>b1 b2 b3 b4"] --> OP
    OP --> R3["a1b1 a2b2 a3b3 a4b4"]
```

```mermaid
flowchart TB
    S["스칼라<br/>한 번에 1개"] --> V["SIMD<br/>한 번에 N개"]
    V --> G["GPU<br/>수천 개 스레드"]
```

## 예시
- NumPy 배열 덧셈 `a + b`는 내부적으로 SIMD 명령을 쓰는 루프로 실행되는 경우가 많다(구현·플랫폼에 따라 다름).
- C 컴파일: `gcc -O3 -march=native loop.c`로 자동 벡터화 여부를 확인하고 `-fopt-info-vec`으로 보고서를 본다(GCC 옵션).
- 실습: 1,000만 개 float 합을 파이썬 for 루프와 `numpy.sum`으로 재 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SIMD | 한 명령·여러 데이터, 한 코어 안 |
| 멀티스레딩 | 여러 코어·스레드가 각자 작업 |
| GPU(SIMT) | 수많은 스레드가 같은 명령을 단계적으로 실행 |
| 벡터 프로세서 | 가변 벡터 길이 명령 |

## 더 읽을거리
- [SIMD (Wikipedia)](https://en.wikipedia.org/wiki/Single_instruction,_multiple_data) — 정의·역사·장단점(직접 읽음)
- [Flynn's taxonomy 관련 MAC/FMA 문서는 내적 하드웨어 글](#dot-product-hardware) — 내적과의 연결
