# cuDNN·cuBLAS

> NVIDIA GPU에서 행렬곱(cuBLAS)과 딥러닝 연산(cuDNN)을 매우 빠르게 해 주는 미리 만들어진 라이브러리. PyTorch 같은 프레임워크가 내부에서 대신 불러 쓴다.

## 쉽게 말하면
GPU는 강력한 주방이고 [CUDA](#cuda)는 주방 사용법이다. 매번 직접 요리법(커널)을 짜는 대신, cuBLAS는 "행렬곱 전문 셰프", cuDNN은 "합성곱·어텐션 전문 셰프"라서 주문만 하면 그 GPU에 가장 맞는 방법으로 만들어 준다. 사용자는 PyTorch에 주문하고, PyTorch가 셰프를 부른다.

## 자세히
- **cuBLAS**(문서 기준 13.5판): BLAS(선형대수 기본 연산)의 GPU 구현. Level-1 벡터, Level-2 행렬-벡터, Level-3 행렬-행렬(GEMM). 딥러닝에서 가장 중요한 건 GEMM이다. 배치 변형(`gemmBatched` 등)과 혼합 타입(`gemmEx`)이 있다.
  - API 3종: 핵심 cuBLAS, 여러 GPU로 나누는 cuBLASXt, GEMM 특화·유연한 cuBLASLt(`cublasLtMatmul`, FP8·FP4 스케일링 지원).
  - 데이터 타입: FP16·BF16·FP32·FP64·INT8·FP8(E4M3·E5M2)·FP4(E2M1). [Tensor Core](#tensor-core)는 Volta(7.0)부터이며 cuBLAS 11.0부터 자동 사용. 최고 성능엔 16바이트 정렬이 필요하다.
- **cuDNN**: 딥러닝 연산 라이브러리. 어텐션(scaled dot-product), 합성곱, 정규화(batch·layer·RMS), 행렬곱, MoE 그룹 행렬곱, 점별 연산, softmax·풀링. 연산을 **그래프**로 기술하면 GPU에 맞는 실행 계획을 고른다.
  - Frontend(Python·C++, 권장)의 graph API와 C 전용 Backend API.
  - 쓰는 곳: PyTorch(직접 연동), JAX/XLA(cuDNN 어텐션), Megatron Core(Transformer Engine 경유), vLLM·SGLang(FlashInfer 경유, 백엔드에 따라).
- 위치: 하드웨어 → CUDA → cuBLAS·cuDNN → PyTorch/JAX → 사용자 코드. AMD에는 비슷한 역할의 별도 라이브러리가 있다(해석).

## 그림으로 보기
```mermaid
flowchart TD
    U["내 모델 코드"] --> P["PyTorch·JAX"]
    P --> L1["cuBLAS<br/>행렬곱"]
    P --> L2["cuDNN<br/>합성곱·어텐션"]
    L1 --> C["CUDA"]
    L2 --> C
    C --> G["GPU·Tensor Core"]
```

```mermaid
sequenceDiagram
    participant Y as 사용자
    participant T as PyTorch
    participant B as cuBLAS
    Y->>T: torch.matmul
    T->>B: GEMM 호출
    B-->>T: GPU 계산 결과
```

## 예시
- `torch.backends.cudnn.benchmark = True`: 입력 크기가 고정이면 cuDNN이 여러 알고리즘을 시험해 가장 빠른 것을 고른다.
- 교육 질문: "GPU 드라이버·CUDA 버전이 맞지 않아 설치 오류가 나는 이유"를 이 계층 그림으로 설명한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| cuBLAS | 일반 선형대수, 특히 행렬곱 |
| cuDNN | 딥러닝 전용 연산(합성곱·어텐션·정규화) |
| [CUDA](#cuda) | 이들이 올라타는 GPU 프로그래밍 플랫폼 |
| [Tensor Core](#tensor-core) | 라이브러리가 활용하는 하드웨어 유닛 |

## 더 읽을거리
- [cuBLAS 문서](https://docs.nvidia.com/cuda/cublas/index.html) — API 종류, 데이터 타입, Tensor Core 사용 조건.
- [cuDNN 문서](https://docs.nvidia.com/deeplearning/cudnn/latest/index.html) — 지원 연산, graph API, 프레임워크 연동.
