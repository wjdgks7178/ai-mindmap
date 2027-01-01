# ROCm Docker 환경 구성

> AMD GPU에서 PyTorch를 쓰려면 드라이버·ROCm 버전을 맞추는 일이 번거롭다. 공식 `rocm/pytorch` Docker 이미지를 받아 **GPU 장치 파일만 컨테이너에 연결**하면, ROCm과 PyTorch가 미리 맞춰진 환경을 바로 쓸 수 있다.

## 쉽게 말하면
요리를 하려는데 재료·도구 버전을 하나하나 맞추기 귀찮을 때, **밀키트 상자**(이미지)를 열어 쓰는 것이다. 단, 상자 속 조리 도구가 주방(호스트 GPU 드라이버)과 연결돼야 하므로 "주방 문 열기"(GPU 장치 연결 옵션)만 직접 해 준다.

## 자세히
(AMD ROCm 설치 문서의 PyTorch 도커 절차 기준)
- **준비물**: 호스트에 AMD GPU 커널 드라이버와 Docker. 이미지는 호스트 드라이버와 호환되는 ROCm 버전이어야 한다([ROCm 호환표](#rocm-compatibility-matrix)).
- **이미지 받기**: 문서의 예시는 `docker pull rocm/pytorch:rocm10.2.0_ubuntu24.04_py3.12_pytorch_release_2.15.0`(ROCm 10.2.0, PyTorch 2.15.0, Python 3.12). 태그에 ROCm·OS·Python·PyTorch 버전이 들어 있다. 버전은 빠르게 바뀌므로 문서에서 최신 태그를 확인한다.
- **실행 명령**(문서 예시):
```bash
docker run -it --rm \
  --device /dev/kfd --device /dev/dri \
  --network=host --ipc=host \
  --group-add=video \
  --cap-add=SYS_PTRACE \
  --security-opt seccomp=unconfined \
  rocm/pytorch:<태그> bash
```
  - `/dev/kfd`는 ROCm 컴퓨트 인터페이스, `/dev/dri`는 GPU 렌더 장치를 컨테이너에 노출한다.
  - `--group-add=video`로 장치 접근 권한 그룹을 준다.
  - `--ipc=host`는 공유 메모리를 호스트와 공유한다(문서 명령에는 `--shm-size`가 없었다).
  - `--cap-add=SYS_PTRACE`와 `--security-opt seccomp=unconfined`는 디버거·프로파일러 사용을 허용한다.
- **확인**(PyTorch 일반 지식, 공식 HIP 노트 본문은 열람 못 함): 컨테이너 안에서 `python -c "import torch; print(torch.version.hip); print(torch.cuda.is_available())"`. ROCm 빌드에서는 `torch.version.hip`에 버전이 나오고, AMD GPU도 `"cuda"` 장치 문자열로 쓴다. 장치 제한은 `HIP_VISIBLE_DEVICES=0,1` 같은 환경변수로 한다.
- **호스트-컨테이너 분리**: 컨테이너에는 사용자 공간 ROCm 스택이 들어 있고, 커널 드라이버는 호스트 것을 쓴다. 그래서 호스트 드라이버만 맞으면 여러 ROCm 버전 컨테이너를 나란히 쓸 수 있다(일반적 설명).
- **주의**: 보안 옵션(`seccomp=unconfined`, `SYS_PTRACE`)은 격리를 약화하므로 공용 서버에서는 필요한 경우에만 쓴다(일반적 보안 원칙).

## 그림으로 보기
```mermaid
flowchart LR
    H["호스트<br/>GPU 커널 드라이버"] -->|"/dev/kfd, /dev/dri"| C["컨테이너<br/>rocm/pytorch"]
    C --> P["PyTorch + ROCm 사용자 공간"]
    P --> G["AMD GPU"]
```

```mermaid
flowchart TB
    A["docker pull"] --> B["docker run + 장치 옵션"]
    B --> C["torch.version.hip 확인"]
    C --> D["학습·추론 실행"]
```

## 예시
- 코드·데이터를 컨테이너에서 쓰려면 `-v $PWD:/workspace`로 폴더를 마운트한다(일반 Docker 옵션).
- 교육 소재: "환경 재현성" 실습 — 같은 이미지 태그를 공유해 모두가 같은 환경에서 시작.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ROCm Docker | 사용자 공간 환경을 이미지로 제공, 드라이버는 호스트 |
| pip 설치 | 호스트에 직접 설치, 버전 충돌 위험 |
| NVIDIA 컨테이너 툴킷 | NVIDIA GPU용 유사 기능(다른 옵션) |
| [PYTORCH_ROCM_ARCH](#pytorch-rocm-arch) | 소스 빌드 시 GPU 아키텍처 지정 |

## 더 읽을거리
- [ROCm: PyTorch 설치(3rd-party)](https://rocm.docs.amd.com/projects/install-on-linux/en/latest/install/3rd-party/pytorch-install.html) — 도커 절차(직접 읽음)
