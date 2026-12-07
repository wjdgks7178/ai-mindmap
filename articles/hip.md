# HIP

> AMD GPU용 C++ 런타임 API 및 커널 언어. CUDA 코드를 AMD로 옮기기 쉽게 설계된 ROCm의 프로그래밍 모델.

## 쉽게 말하면
NVIDIA용으로 쓴 레시피(CUDA)를 AMD 주방에서 쓰려면 도구 이름만 바꿔 읽으면 되도록 거의 같은 형식의 번역판(HIP)을 만든 것이다. 다만 완전 자동 번역이 아니라 손볼 곳은 남는다.

## 자세히
(AMD ROCm 문서 HIP·HIPIFY 페이지 기준)
- **정의**: [ROCm](#rocm) 플랫폼의 일부로, CPU와 AMD GPU에서 돌아가는 단일 소스 애플리케이션을 쓰게 해 주는 C++ 런타임 API와 커널 언어.
- **특징**: 얇은 API라 ROCm 직접 코딩 대비 성능 오버헤드가 거의 없다. 템플릿·람다·클래스·네임스페이스 등 현대 C++을 지원한다. 스트림·이벤트·메모리 관리 런타임 API, 짧은 벡터 헤더와 수학 함수, GPU 하드웨어 기능용 내장 함수를 제공한다. 호스트 코드는 장치 버퍼 할당, 데이터 이동, 커널 실행, 동기화를 한다.
- **CUDA와의 관계**: hipFFT·hipBLAS 같은 ROCm 라이브러리는 CUDA 대응 라이브러리와 API 호환을 제공한다. 그러나 문서는 HIP이 **드롭인 대체가 아니며** 이식에 수작업 코딩과 성능 튜닝이 보통 필요하다고 명시한다.
- **HIPIFY 도구**: clang 프런트엔드와 Perl 기반. `hipify-clang`은 CUDA를 Clang으로 파싱해 문법·API 호출·커널 실행 차이까지 변환하고, `hipify-perl`은 단순 치환이라 간단한 프로그램에 적합하지만 변환 실패 탐지는 약하다. CUDA 런타임 API 호출, 커널 실행 구문, `__global__`·`__device__` 같은 키워드, HIP 대응 라이브러리 함수를 바꿀 수 있다.
- **한계**: 모든 CUDA 코드를 매끄럽게 변환하지 못한다. HIP 대응이 없는 CUDA·서드파티 라이브러리는 변환 불가. NVIDIA에 맞춰 튜닝한 코드는 AMD에서 재작업이 필요할 수 있다. 변환 후 정확성 검토·미지원 구문 교체·테스트·성능 튜닝을 한다.
- **NVIDIA에서도 빌드**: Cornell CVW 문서에 따르면 HIP은 AMD·NVIDIA 양쪽을 겨냥해 설계됐고, 컴파일러 래퍼 `hipcc`가 NVIDIA 하드웨어용 빌드에서는 CUDA 컴파일러로 전환한다. 문법이 CUDA와 매우 비슷해 대부분의 API 호출이 단순한 이름 변환이며, 핵심 기능(메모리 할당·커널 실행)만 쓰는 코드는 비교적 쉽게 옮길 수 있다고 한다.

## 그림으로 보기
```mermaid
flowchart LR
    C["CUDA 소스"] --> H["HIPIFY 변환"] --> P["HIP 소스"] --> A["AMD GPU 실행"]
    H --> M["수작업 보정·튜닝"]
    M --> P
```

```mermaid
flowchart TB
    R["ROCm"] --> HIP["HIP<br/>런타임 + 커널 언어"]
    R --> L["hipBLAS, hipFFT<br/>라이브러리"]
```

## 예시
- `cudaMalloc` → `hipMalloc`, `cudaMemcpy` → `hipMemcpy`처럼 접두어가 바뀌고 `__global__` 커널은 그대로 쓰는 식(일반적 설명).
- 터미널에서 `hipify-perl kernel.cu > kernel.hip.cpp`로 간단한 변환 시도(일반적 사용 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CUDA | NVIDIA 전용 프로그래밍 모델 |
| HIP | AMD용, CUDA와 닮은 API |
| HIPIFY | CUDA→HIP 변환 도구 |
| [ROCm](#rocm) | HIP이 속한 AMD GPU 소프트웨어 스택 |

## 더 읽을거리
- [GPU portability interfaces (Cornell CVW)](https://cvw.cac.cornell.edu/gpu-migration-portability/gpu-portability-solutions/gpu-portability-interfaces) — HIP과 CUDA 이식성 비교
- [HIP이란? (ROCm 문서)](https://rocm.docs.amd.com/projects/HIP/en/latest/what_is_hip.html) — 개요와 특징
- [HIPIFY (ROCm 문서)](https://rocm.docs.amd.com/projects/HIPIFY/en/latest/index.html) — 변환 도구와 한계
