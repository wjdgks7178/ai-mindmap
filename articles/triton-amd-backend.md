# Triton의 AMD 백엔드

> Triton은 파이썬으로 GPU 커널을 쓰게 해 주는 언어·컴파일러다. 같은 파이썬 커널 코드를 **NVIDIA와 AMD GPU(ROCm 6.2 이상) 양쪽에서** 컴파일할 수 있으며, AMD 쪽 코드 생성기가 이 "AMD 백엔드"다. 저장소의 `third_party/amd`에 있다.

## 쉽게 말하면
CUDA나 HIP으로 GPU 커널을 직접 쓰는 건 기계어에 가까운 수작업이다. Triton은 "파이썬으로 계산 의도만 쓰면" 컴파일러가 각 GPU에 맞는 코드를 뽑아 준다. AMD 백엔드는 **AMD GPU 전용 번역기**다. 같은 원고(Triton 커널)를 엔비디아어와 AMD어로 각각 번역해 준다고 보면 된다.

## 자세히
- **Triton이란**(공식 저장소): "매우 효율적인 맞춤 딥러닝 프리미티브를 쓰기 위한 언어와 컴파일러". CUDA보다 생산적이면서 다른 DSL보다 유연한 것을 목표로 한다. MIT 라이선스, `pip install triton`, CPython 3.10~3.14용 휠.
- **지원 하드웨어**: NVIDIA 컴퓨트 능력 8.0 이상, **AMD GPU는 ROCm 6.2 이상**, CPU는 개발 중. 플랫폼은 Linux.
- **AMD 백엔드 위치**: 업스트림 저장소의 `third_party/amd`. `driver.py`가 HIP 런타임(`libamdhip64.so`)을 불러오고 ROCm 설치 위치를 찾는다(검색 결과의 파일 경로 설명). 컴파일 단계의 세부(Triton IR → AMD 전용 최적화 → LLVM → 코드 오브젝트)는 이 글에서 직접 확인하지 못했다.
- **릴리스 메모**(검색 요약): Triton 3.6에서 MI300용 FP4→BF16 변환 최적화가 들어갔고, 이후 릴리스에서 AMD 코드 생성이 별도 LLVM 버전을 쓴다는 언급이 있다.
- **AMD 튜토리얼**(ROCm AI Developer Hub): MI300X, Ubuntu 22.04/24.04, ROCm 6.2~6.4에서 `rocm/pytorch` 도커 이미지를 쓰고 기존 Triton을 지우고 소스에서 v3.8.0을 빌드한 뒤, 벡터 덧셈 커널의 결과가 PyTorch `x + y`와 최대 차이 0.0임을 확인한다.
- **커널 구조**: `@triton.jit` 함수 안에서 `tl.program_id`로 블록 번호를 얻고 `tl.arange`로 오프셋을 만든 뒤 `tl.load`/`tl.store`에 **mask**를 줘 경계를 막는다. `BLOCK_SIZE`는 `tl.constexpr` 컴파일 시간 상수. 호출은 `add_kernel[grid](...)`로 비동기 실행된다([GPU 커널 실행](#gpu-kernel-launch)).
- **튜닝 요점**: 튜토리얼은 softmax 커널로 메모리 패스를 줄이는 방법(온라인 softmax, 융합)과 `num_warps`·`num_stages`·점유율 조정을 보인다. 최신 Triton 빌드로 올리면 AMD 커널 성능이 좋아질 수 있다(최적화 패스가 자주 갱신됨).
- **의미**: CUDA 코드를 [HIPIFY](#hipify)로 옮기는 길과 별개로, 처음부터 Triton으로 쓰면 벤더 이식성을 얻는다. PyTorch의 컴파일러(TorchInductor)도 Triton 커널을 생성한다(일반 지식, 이 글에서 미확인).

## 그림으로 보기
```mermaid
flowchart LR
    P["파이썬 Triton 커널<br/>@triton.jit"] --> T["Triton 컴파일러"]
    T --> N["NVIDIA 백엔드"]
    T --> A["AMD 백엔드<br/>third_party/amd"]
    A --> H["HIP 런타임 → AMD GPU"]
```

```mermaid
flowchart TB
    K["커널 작성"] --> M["mask로 경계 처리"]
    M --> G["grid·BLOCK_SIZE 선택"]
    G --> TU["num_warps·num_stages 튜닝"]
```

## 예시
```python
@triton.jit
def add_kernel(x_ptr, y_ptr, out_ptr, n, BLOCK_SIZE: tl.constexpr):
    pid = tl.program_id(0)
    offs = pid * BLOCK_SIZE + tl.arange(0, BLOCK_SIZE)
    mask = offs < n
    tl.store(out_ptr + offs, tl.load(x_ptr + offs, mask=mask) + tl.load(y_ptr + offs, mask=mask), mask=mask)
```
- AMD에서 실행: ROCm 빌드 PyTorch 텐서(`device="cuda"`)를 넘기면 같은 코드가 AMD GPU에서 돈다([ROCm Docker 환경 구성](#rocm-docker-setup)).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Triton AMD 백엔드 | 파이썬 DSL → AMD GPU 코드 |
| HIP | C++ 기반 이식형 GPU API |
| [HIPIFY](#hipify) | CUDA 소스를 HIP으로 변환 |
| TorchInductor | PyTorch 그래프 컴파일러(Triton 사용) |

## 더 읽을거리
- [triton-lang/triton](https://github.com/triton-lang/triton) — 지원 하드웨어·설치(직접 읽음)
- [ROCm AI Developer Hub: Triton 커널 개발](https://rocm.docs.amd.com/projects/ai-developer-hub/en/latest/notebooks/gpu_dev_optimize/triton_kernel_dev.html) — MI300X 튜토리얼(직접 읽음)
