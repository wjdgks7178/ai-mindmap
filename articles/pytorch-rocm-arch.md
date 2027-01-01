# PYTORCH_ROCM_ARCH

> PyTorch·vLLM 같은 도구를 **소스에서 ROCm용으로 빌드할 때 어느 AMD GPU 아키텍처(gfx 코드)용 코드를 만들지 지정하는 환경변수**. 세미콜론으로 여러 개를 나열할 수 있고, 내 GPU 하나만 지정하면 빌드가 훨씬 빠르다.

## 쉽게 말하면
옷 공장이 "모든 사이즈를 다 만들까, 내 사이즈 하나만 만들까"를 정하는 주문서다. 여러 사이즈(아키텍처)를 다 만들면 어느 GPU에서나 입을 수 있지만 시간이 오래 걸리고 파일이 커진다. 내가 쓸 GPU 하나만 고르면 빨리 끝난다.

## 자세히
- **형식**: `export PYTORCH_ROCM_ARCH="gfx942"`(단일) 또는 `"gfx90a;gfx942"`(MI210·MI250과 MI300 함께). 값은 GPU의 gfx 타깃이다(MI300 = gfx942, MI200 = gfx90a, MI350 = gfx950 — vLLM 문서 기준, [ROCm 호환표](#rocm-compatibility-matrix)).
- **내 GPU 확인**: `rocminfo | grep gfx` (검색에서 확인한 AMD 안내; 직접 실행해 보지는 않음).
- **vLLM 소스 빌드 예**(공식 문서):
```bash
export PYTORCH_ROCM_ARCH="gfx942"     # 단일 아키텍처 (권장, 더 빠름)
# export PYTORCH_ROCM_ARCH="gfx90a;gfx942"
python3 setup.py develop
```
  문서는 빌드가 5~10분 걸릴 수 있고 ROCm 소스 설치에는 `pip install .`가 동작하지 않는다고 적는다. vLLM은 ROCm 6.3 이상(MI350은 7.0 이상)을 요구한다고 밝힌다.
- **Docker 빌드 옵션**(vLLM 문서): `--set vllm-openai.args.ARCH=gfx942`로 vLLM만, `--set stack-rocm.args.FA_ROCM_ARCH=gfx942`로 FlashAttention만 내 GPU용으로 컴파일. 값을 비우면 전체 `PYTORCH_ROCM_ARCH` 목록을 쓴다. 기반 이미지 없이 처음부터 빌드하면 몇 시간이 걸린다.
- **기본 동작**: 변수를 지정하지 않으면 미리 만든 이미지·빌드는 여러 아키텍처를 한꺼번에 대상으로 삼는다는 설명이 있다(오래된 자료 기준, 목록은 버전마다 다름).
- **잘못 지정하면**: 내 GPU와 맞지 않는 코드만 들어 있으면 "no kernel image" 류 오류가 날 수 있다(일반적 증상, 이 글에서 재현하지는 않음).

## 그림으로 보기
```mermaid
flowchart LR
    V["PYTORCH_ROCM_ARCH=gfx942"] --> B["소스 빌드"]
    B --> K["gfx942용 GPU 커널 생성"]
    K --> R["MI300 계열에서 실행"]
```

```mermaid
flowchart TB
    S["단일 아키텍처"] --> F["빌드 빠름 · 파일 작음"]
    M["여러 아키텍처<br/>gfx90a;gfx942"] --> G["범용 · 빌드 느림"]
```

## 예시
- MI300X 한 종류만 쓰는 서버: `PYTORCH_ROCM_ARCH=gfx942`로 vLLM을 소스 빌드해 시간을 줄인다.
- 혼합 클러스터(MI250 + MI300): `"gfx90a;gfx942"`로 한 번에 빌드해 모든 노드에 배포한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PYTORCH_ROCM_ARCH | ROCm 빌드의 대상 GPU 아키텍처 |
| TORCH_CUDA_ARCH_LIST | NVIDIA CUDA 빌드의 대응 변수(일반 지식) |
| [HIP_VISIBLE_DEVICES](#hip-visible-devices) | 실행 시 보이는 GPU 선택 |
| [gfx 타깃](#gfx-target) | 값으로 쓰이는 GPU 코드 이름 |

## 더 읽을거리
- [vLLM GPU 설치 안내](https://docs.vllm.ai/en/stable/getting_started/installation/gpu/) — ROCm 빌드·PYTORCH_ROCM_ARCH(직접 읽음)
- [ROCm 호환성 매트릭스](https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html) — gfx 코드별 GPU(직접 읽음)
