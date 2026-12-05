# CUDA

> Nvidia가 만든 독점 병렬 컴퓨팅 플랫폼·API. GPU에서 범용 계산을 돌리는 표준적 방법이며 딥러닝 소프트웨어 생태계의 기반이다.

## 쉽게 말하면
GPU라는 거대한 공장에 작업 지시서를 쓰는 공용 언어다. 이 언어로 쓴 프로그램이 대부분의 AI 라이브러리 밑바닥에 깔려 있어, 공장(Nvidia GPU)을 갈아타기 어려운 이유가 된다.

## 자세히
(Wikipedia 「CUDA」 기준)
- **기원**: 2004년 Nvidia가 Ian Buck과 John Nickolls를 영입해 Buck의 Brook 언어를 CUDA로 발전시켰다. 공식 출시는 2007년.
- **실행 모델**: 호스트 CPU가 장치(GPU)에서 커널을 실행한다. 커널은 블록들의 격자(grid)로 병렬 실행되고, 블록은 32 스레드의 워프로 나뉘어 SIMD 방식으로 돈다. 블록은 스트리밍 멀티프로세서, 스레드는 코어에 대응한다.
- **언어**: CUDA C/C++를 nvcc로 PTX로 컴파일. CUDA Fortran과 Python도 지원(cuPyNumeric 같은 라이브러리).
- **라이브러리**: cuBLAS(선형대수), cuFFT, cuRAND, cuSOLVER·cuSPARSE, NPP 등. 문서는 cuDNN은 다루지 않는다.
- **딥러닝**: 2015년경부터 개발이 머신러닝·신경망 작업으로 쏠렸다. 신경망 학습과 LLM 추론이 사용처.
- **종속성**: CUDA는 독점이며 Nvidia GPU에서만 돈다. Intel oneAPI와 AMD ROCm은 오픈소스이고, HIP, ZLUDA, chipStar, SCALE 같은 프로젝트가 CUDA 코드를 다른 하드웨어에서 돌리려 한다.
- 흐름: [AI와 GPU의 역사](#ai-hardware-gpu-history), [GPU 기초](#gpu-basics).

## 그림으로 보기
```mermaid
flowchart LR
    C["호스트 CPU"] -->|커널 실행| K["GPU 커널"] --> B["블록 격자"] --> W["워프 32 스레드"]
```

```mermaid
flowchart TB
    A["AI 라이브러리<br/>PyTorch 등"] --> L["cuBLAS·cuDNN 등"] --> CU["CUDA"] --> G["Nvidia GPU"]
```

## 예시
- 실무: GPU 인스턴스 선택 시 CUDA 버전과 라이브러리 호환성을 확인하는 이유.
- 교육: "왜 AI 칩 경쟁에서 소프트웨어 생태계가 중요한가"를 CUDA로 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CUDA | Nvidia 전용 플랫폼 |
| ROCm | AMD의 오픈소스 대응 |
| OpenCL | 벤더 독립 표준 |

## 더 읽을거리
- [CUDA (Wikipedia)](https://en.wikipedia.org/wiki/CUDA) — 기원·모델·라이브러리·종속성.
