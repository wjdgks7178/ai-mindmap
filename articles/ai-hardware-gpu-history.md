# AI와 GPU의 역사

> 그래픽 처리 장치(GPU)가 게임용 칩에서 AI 연산의 주력으로 바뀐 과정. 행렬 연산을 대규모로 병렬 처리하는 구조가 딥러닝과 맞았다.

## 쉽게 말하면
계산원 한 명이 빠르게 계산하는 대신(CPU), 계산원 수천 명이 단순 계산을 동시에 하는(GPU) 계산실이 신경망 학습에 훨씬 유리했다. 신경망 학습은 같은 종류의 곱셈·덧셈을 엄청나게 반복하기 때문이다.

## 자세히
- **GPGPU 이전(2001~2006)**: 2001년경 그래픽 프로세서에 프로그래밍 가능한 셰이더와 부동소수점이 생기며 범용 계산이 가능해졌다. 2003년 두 연구 그룹이 서로 독립적으로 GPU 기반 선형대수 방법을 만들어 CPU보다 빠르게 돌렸다. 초기에는 문제를 OpenGL·Direct3D 그래픽 연산으로 바꿔야 했고 Sh/RapidMind, Brook, Accelerator 같은 언어가 부담을 줄였다.
- **CUDA**: Nvidia가 그래픽 개념 대신 익숙한 HPC 개념으로 프로그래밍하게 했다. 출처 문서에 2006년 출시, 2007년 공개라는 서술이 엇갈린다. 이후 DirectCompute, OpenCL 같은 벤더 독립 API.
- **왜 맞나**: 행렬·벡터 연산이 GPU 하드웨어에 잘 대응하고, 클럭은 낮아도 처리 요소 수가 CPU보다 훨씬 많다. 이상적인 작업은 큰 데이터, 높은 병렬성, 낮은 데이터 의존성.
- **딥러닝 전용화**: 딥러닝용 GPU는 FP16, 패킹 정수 연산, 전용 행렬 유닛(텐서 코어)에 크게 투자한다.
- **AI 역사와의 접점**: 2012년 [AlexNet](#deep-learning-revolution-2012)은 GTX 580 두 장으로 학습했고, [트랜스포머](#attention-is-all-you-need-2017)는 병렬화로 GPU 효율을 극대화했다. 이후 크기 경쟁은 [GPU 기초](#gpu-basics)와 [학습·추론 비용](#training-inference-cost) 문제로 이어진다.
- 한계: 딥러닝 도입의 정확한 시작 연도는 이 출처가 다루지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
    G["게임용 GPU"] --> P["프로그래밍 가능 셰이더 2001~"] --> C["CUDA 2006~2007"] --> D["딥러닝 학습 2012~"] --> T["텐서 코어·대형 클러스터"]
```

```mermaid
flowchart TB
    CPU["CPU<br/>소수 코어·복잡한 제어"]
    GPU["GPU<br/>수천 처리 요소·단순 병렬"]
    GPU --> M["행렬 곱 대량 처리"]
```

## 예시
- 교육: 숫자 1,000개 합산을 "한 명이 순서대로 vs 100명이 10개씩"으로 비유.
- 도입: LLM 서비스 비용 설명에서 GPU 시간이 왜 핵심 비용인지 연결.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GPU | 병렬 연산 장치 |
| CPU | 순차·복잡 제어에 강한 범용 장치 |
| CUDA | Nvidia의 GPU 프로그래밍 플랫폼 |
| [GPU 기초](#gpu-basics) | 하드웨어 구조 설명 |

## 더 읽을거리
- [General-purpose computing on GPUs (Wikipedia)](https://en.wikipedia.org/wiki/General-purpose_computing_on_graphics_processing_units) — GPGPU 역사와 구조.
