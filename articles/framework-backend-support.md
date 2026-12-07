# 프레임워크 백엔드 지원

> PyTorch 같은 AI 프레임워크가 NVIDIA(CUDA) 외의 하드웨어(AMD ROCm 등)에서 돌아가는 범위와 설치 방식. 칩을 고를 때 "내가 쓰는 프레임워크가 되는가"가 핵심 질문이다.

## 쉽게 말하면
새 프린터를 사기 전 "내 컴퓨터 드라이버가 있나?"를 확인하는 것과 같다. 칩이 아무리 좋아도 프레임워크가 그 칩을 지원하지 않으면 쓸 수 없다. 다행히 ROCm용 PyTorch는 코드를 거의 그대로 쓰도록 만들어져 있다.

## 자세히
(AMD ROCm 문서 "PyTorch on ROCm installation" 이전 안내 페이지, 2026-12 열람 기준)
- **설치 방법 4가지**: ① 사전 빌드 Docker 이미지(권장, `rocm/pytorch:latest` 또는 태그 이미지), ② pytorch.org에서 Linux·pip·ROCm을 선택해 받는 wheel(예시 명령은 ROCm 7.2 nightly 인덱스), ③ `rocm/pytorch:latest`에서 소스 빌드, ④ PyTorch 업스트림 Dockerfile(`.ci/docker`).
- **검증된 조합**: Docker 태그가 ROCm 7.2.4 + PyTorch 2.9.1·2.8.0·2.7.1을 대상으로 한다. 이미지는 Python 3.12(Ubuntu 24.04), Python 3.10(Ubuntu 22.04). 해당 페이지는 Linux 대상이며, 버전은 빠르게 바뀌니 호환표를 다시 확인해야 한다.
- **`torch.cuda` 그대로**: ROCm 빌드에서도 `torch.cuda.is_available()`로 GPU를 확인한다(문서의 검증 명령, Radeon 가이드는 `torch.cuda.get_device_name(0)` 사용). 즉 기존 CUDA용 PyTorch 코드가 이름 변경 없이 도는 경우가 많다(해석).
- **HIP 변환**: 소스 빌드는 CUDA 소스를 [HIP](#hip)으로 변환한 뒤 빌드한다(검색 결과 요약).
- **아키텍처 지정**: `rocminfo | grep gfx`로 GPU 아키텍처를 확인하고 `export PYTORCH_ROCM_ARCH=gfx90a` 처럼 지정하면 소스 빌드가 빨라진다.
- **Docker 실행 플래그**: `--device=/dev/kfd --device=/dev/dri --group-add video --ipc=host --shm-size 8G` 등.
- **wheel 주의**: 검색 결과에 따르면 AMD는 pytorch.org의 ROCm wheel보다 자사 Radeon wheel 저장소를 권장한다(pytorch.org 쪽은 AMD가 충분히 검증하지 않았다는 취지).
- 지원 GPU 목록은 별도 시스템 요구사항 페이지에서 확인해야 한다(이 글에서 열지 못함).

## 그림으로 보기
```mermaid
flowchart TB
    P["PyTorch 코드<br/>torch.cuda"] --> C["CUDA 빌드 → NVIDIA"]
    P --> R["ROCm 빌드 → AMD"]
    P --> O["기타 백엔드"]
```

```mermaid
flowchart LR
    D["Docker 이미지"] --> V["import torch 확인"] --> G["torch.cuda.is_available()"] --> T["학습·추론"]
```

## 예시
- `docker run -it --device=/dev/kfd --device=/dev/dri rocm/pytorch:latest` 후 `python3 -c 'import torch; print(torch.cuda.is_available())'`.
- 사내 GPU 구매 검토: 쓰는 라이브러리(vLLM, FlashAttention 등)의 ROCm 지원 여부를 표로 확인(해석).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 프레임워크 백엔드 | 프레임워크가 하드웨어에 연산을 맡기는 계층 |
| [ROCm](#rocm) | AMD 쪽 소프트웨어 스택 |
| [CUDA](#cuda) | NVIDIA 쪽 스택 |
| [벤더 종속](#vendor-lock-in-ai-chips) | 이 지원 범위가 좁을수록 심해짐 |

## 더 읽을거리
- [PyTorch on ROCm installation (ROCm 문서)](https://rocm.docs.amd.com/projects/install-on-linux/en/latest/install/3rd-party/pytorch-install.html) — 설치 옵션·검증 조합(이전 안내 페이지, 새 위치는 ai-ecosystem 문서)
