# ROCm

> AMD의 오픈소스 GPU 컴퓨팅 소프트웨어 스택. Nvidia의 CUDA에 대응하는 대안이며 HIP 프로그래밍 모델이 핵심이다.

## 쉽게 말하면
GPU라는 같은 종류의 공장에 쓰는 작업 지시서 언어가 CUDA(Nvidia 전용)만 있는 것은 아니다. AMD가 공개 설계로 만든 대체 언어·도구 묶음이 ROCm이다.

## 자세히
(Wikipedia 「ROCm」 기준)
- **기원**: 2016년경 AMD의 Boltzmann Initiative와 함께 시작. 이름은 원래 Radeon Open Compute platform의 약자였으나 지금은 약어로 취급하지 않는다.
- **프로그래밍 모델**: HIP(GPU 커널 기반), OpenMP(지시문 기반), OpenCL. HIP은 이식성을 목표로 하고 Nvidia 하드웨어로도 경로를 낼 수 있다.
- **프레임워크**: PyTorch, TensorFlow, ONNX, MXNet, CuPy, Caffe 등의 백엔드.
- **하드웨어**: 주로 AMD Instinct 가속기와 Radeon Pro 같은 전문가용 GPU 대상. 같은 아키텍처를 공유하는 소비자용 GPU·APU도 대체로 동작하지만 공식 지원은 아니다.
- **CUDA와의 차이**: CUDA는 폐쇄형이고 ROCm은 GPU 펌웨어를 제외하면 오픈소스. CUDA는 폭넓은 소비자용 GPU에서 돌고 ROCm은 전문가용 하드웨어 중심 지원. 2022년 기준 AMD의 LLVM 업스트림 반영이 늦고 OpenCL 버전이 경쟁사에 뒤진다는 서술이 있다.
- 지금의 상태는 시간이 지나며 크게 바뀔 수 있으니 최신 지원 목록을 확인해야 한다(일반 주의). 비교의 맥락은 [CUDA](#cuda)와 [AI 칩 종속성](#vendor-lock-in-ai-chips).

## 그림으로 보기
```mermaid
flowchart TB
    F["PyTorch·TensorFlow"] --> C["CUDA → Nvidia GPU"]
    F --> R["ROCm/HIP → AMD GPU"]
```

```mermaid
flowchart LR
    H["HIP 코드"] --> A["AMD GPU"]
    H --> N["Nvidia GPU 경로 가능"]
```

## 예시
- 선택: 클라우드에서 AMD Instinct 인스턴스를 쓰려면 사용하는 프레임워크의 ROCm 지원 여부와 버전을 확인.
- 교육: 같은 모델 학습을 CUDA와 ROCm으로 돌릴 때 소프트웨어 호환성이 비용·일정에 미치는 영향 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ROCm | AMD의 오픈소스 스택 |
| [CUDA](#cuda) | Nvidia 독점 플랫폼 |
| OpenCL | 벤더 독립 표준 API |

## 더 읽을거리
- [ROCm (Wikipedia)](https://en.wikipedia.org/wiki/ROCm) — 기원·모델·하드웨어·한계.
