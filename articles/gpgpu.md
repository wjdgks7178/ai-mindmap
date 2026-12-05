# GPGPU

> 그래픽 처리 장치(GPU)를 그래픽이 아닌 범용 계산에 쓰는 것(General-Purpose computing on GPUs).

## 쉽게 말하면
원래 게임 화면만 그리던 수천 개의 작은 계산기를, 과학 계산·AI 학습에도 쓰자는 발상이다. 같은 계산을 대량으로 동시에 해야 하는 일에 특히 잘 맞는다.

## 자세히
(Wikipedia 「General-purpose computing on graphics processing units」와 「Hardware acceleration」 기준)
- **시작**: 2001년경 GPU에 프로그래밍 가능한 셰이더와 부동소수점이 생기면서 현실적이 됐다. 2003년 두 연구 그룹이 서로 독립적으로 GPU 기반 선형대수 방법을 만들어 CPU 버전보다 빨랐다.
- **초기 방식**: 문제를 OpenGL·Direct3D 그래픽 연산으로 바꿔야 했다. 배열을 텍스처에 올리고 사각형을 그린 뒤 픽셀 셰이더를 적용해 결과를 읽어 오는 "고전적" 파이프라인. Sh/RapidMind, Brook, Accelerator 같은 언어가 부담을 줄였다.
- **CUDA 이후**: 그래픽 개념 대신 HPC 개념으로 프로그래밍. DirectCompute, OpenCL 같은 벤더 독립 API가 뒤따랐다([CUDA](#cuda)).
- **잘 맞는 문제**: 행렬·벡터 연산, 큰 데이터, 높은 병렬성, 데이터 요소 간 의존성이 낮은 작업. GPU는 클럭이 낮아도 처리 요소 수가 CPU보다 훨씬 많다. 신경망이 대표적 응용 분야.
- **하드웨어 가속의 큰 그림**: GPU, TPU(다선형대수), FPGA, ASIC이 있고, 범용에서 맞춤으로 갈수록 효율이 오르는 대신 유연성이 준다(Hardware acceleration 문서). 이 문서는 GPGPU 세부를 깊이 다루지 않는다.
- 이어서 [AI와 GPU의 역사](#ai-hardware-gpu-history), [텐서 코어](#tensor-core), [TPU](#tpu).

## 그림으로 보기
```mermaid
flowchart LR
    G["게임 그래픽 전용 2001 이전"] --> P["프로그래밍 가능 셰이더"] --> H["그래픽 API로 범용 계산"] --> C["CUDA 등 범용 프로그래밍"]
```

```mermaid
flowchart TB
    W["작업 유형"] --> Y["큰 데이터·병렬·독립적: GPU 유리"]
    W --> N["순차·분기 많음: CPU 유리"]
```

## 예시
- 신경망 학습, 과학 시뮬레이션, 영상 처리처럼 같은 연산을 대량 반복하는 일.
- 교육: 숫자 100만 개의 합계를 CPU 한 명이 하는 것과 GPU 수천 명이 나눠 하는 것을 비유로 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GPGPU | GPU를 범용 계산에 사용하는 것 |
| CUDA | Nvidia의 GPGPU 플랫폼 중 하나 |
| ASIC | 한 작업에 고정된 맞춤 칩 |

## 더 읽을거리
- [General-purpose computing on graphics processing units (Wikipedia)](https://en.wikipedia.org/wiki/General-purpose_computing_on_graphics_processing_units) — 역사·구조.
- [Hardware acceleration (Wikipedia)](https://en.wikipedia.org/wiki/Hardware_acceleration) — 가속기 유형과 절충.
