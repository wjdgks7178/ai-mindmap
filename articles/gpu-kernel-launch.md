# GPU 커널 실행(kernel launch)

> CPU(호스트)가 GPU에서 돌 함수(커널)를 **"블록 몇 개 × 블록당 스레드 몇 개"** 로 지정해 띄우는 동작. 호출은 비동기라 CPU는 곧바로 다음 줄로 넘어가고, 결과가 필요하면 동기화를 해야 한다.

## 쉽게 말하면
공장장(CPU)이 작업 지시서(커널)를 내려 보내며 "조 256명짜리 팀을 4,096개 투입해라"라고 명령하는 것이다. 공장장은 지시를 내린 뒤 기다리지 않고 다른 일을 하다가, 완성품이 필요해지면 "다 끝났나?"를 확인(동기화)한다. 각 작업자(스레드)는 자기 번호표(threadIdx, blockIdx)를 보고 자기 몫의 부품만 처리한다.

## 자세히
(HIP 공식 프로그래밍 모델 문서 기준)
- **표시와 문법**: GPU에서 도는 함수는 `__global__`. 실행은 `kernel<<<grid, block, sharedBytes, stream>>>(args...)` 또는 함수형 `hipLaunchKernelGGL(kernel, grid, block, sharedBytes, stream, args...)`. 후자는 기본적으로 앞 문법으로 펼쳐지며, 템플릿·오버로드 커널에는 `HIP_TEMPLATE_KERNEL_LAUNCH`를 정의한다.
- **격자와 블록**: grid = 실행할 블록 수, block = 블록당 스레드 수. 총 스레드 수 = 블록 수 × 블록당 스레드 수. 1D·2D·3D로 지정하며 y, z 기본값은 1. 블록 크기는 하드웨어 제한이 있고 보통 1024스레드가 상한이다.
- **번호표**: `threadIdx`(블록 안 위치), `blockIdx`(격자 안 위치), `blockDim`(블록 크기). 1D 전역 인덱스는 `i = threadIdx.x + blockIdx.x * blockDim.x`. 각 스레드가 자기 값으로 코드를 실행한다.
- **경계 검사**: 마지막 블록이 일부만 찰 수 있어 `if (i < n)`처럼 범위를 막는다.
- **올림 나눗셈**: 블록 수는 `(n + block.x - 1) / block.x`로 계산한다.
- **비동기 실행**: 런치는 즉시 반환된다. 스트림을 주지 않으면 기본 스트림이고, 같은 스트림 안 작업은 발행 순서로, 다른 스트림 작업은 동시에 실행될 수 있다. 결과를 읽기 전 스트림·이벤트로 동기화해야 한다(`hipStreamSynchronize` 등).
- **실행 단위**: 블록 안 스레드는 장치에서 웨이브프론트(워프) 단위로 같이 실행된다. AMD CDNA는 64스레드, 블록 크기는 보통 64의 배수가 효율적이다([CDNA 아키텍처](#cdna-architecture)).
- **오버헤드(일반론)**: 런치마다 수 마이크로초 수준의 CPU 오버헤드가 있어, 작은 커널을 너무 많이 띄우면 병목이 된다. 그래서 커널 융합이나 그래프 실행을 쓴다(이 글에서 수치는 확인하지 않음).

## 그림으로 보기
```mermaid
flowchart LR
    H["호스트 CPU"] -->|"kernel<<<grid, block>>>"| G["GPU"]
    H --> N["다음 코드 계속 실행<br/>비동기"]
    G --> D["완료"]
    H -->|"동기화"| D
```

```mermaid
flowchart TB
    GR["격자 grid"] --> B0["블록 0"]
    GR --> B1["블록 1"]
    GR --> BN["블록 N"]
    B0 --> T["스레드 0…255<br/>i = threadIdx.x + blockIdx.x*blockDim.x"]
```

## 예시
```cpp
__global__ void AddKernel(float* a, const float* b, int n) {
    int i = threadIdx.x + blockIdx.x * blockDim.x;
    if (i < n) a[i] += b[i];
}
dim3 block(256);
dim3 grid((n + block.x - 1) / block.x);
AddKernel<<<grid, block, 0, stream>>>(d_a, d_b, n);
hipStreamSynchronize(stream);
```
- n = 1,048,576이면 grid = 4,096블록(256스레드씩) = 정확히 n개 스레드.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 커널 런치 | GPU 함수 호출을 비동기로 예약 |
| 일반 함수 호출 | 끝나야 반환 |
| 스트림 | 런치·복사 작업의 순서 큐 |
| [HIP](#hip) | 이 문법을 제공하는 프로그래밍 모델 |

## 더 읽을거리
- [HIP 프로그래밍 모델](https://rocm.docs.amd.com/projects/HIP/en/latest/understand/programming_model.html) — 런치 문법·스레드 인덱싱·스트림(직접 읽음)
- [CUDA→HIP 이식 절차](#cuda-to-hip-porting) — 런치 바운드 변환 등
