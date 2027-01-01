# ROCm 호환표

> ROCm이 **어떤 GPU·운영체제·커널·드라이버·프레임워크 버전 조합에서 공식 지원되는지** 정리한 AMD의 표. ROCm은 펌웨어·커널 드라이버·사용자 공간 라이브러리가 맞물려 돌아가므로, 설치 전에 이 표로 조합을 확인하는 것이 출발점이다.

## 쉽게 말하면
부품 호환표가 있는 조립 컴퓨터 같다. 메인보드(GPU), 운영체제, 커널 드라이버, 프레임워크의 **세대가 서로 맞아야** 한다. 표에 없는 조합은 될 수도 있지만 문제가 생겨도 공식 도움을 받기 어렵다.

## 자세히
(ROCm 공식 호환성 문서의 2027년 초 기준 요약 — 버전은 계속 바뀐다)
- **최신 버전**: ROCm 10.2.0(Linux·Windows).
- **지원 GPU(Instinct)**: MI355X·MI350X·MI350P(gfx950, CDNA4), MI325X·MI300X·MI300A(gfx942, CDNA3), MI250X·MI250·MI210(gfx90a, CDNA2), MI100(gfx908, CDNA). **gfx 값은 LLVM 컴파일 타깃 이름**이다([CDNA 아키텍처](#cdna-architecture)).
- **Radeon·APU**: RX 9000(gfx1200·1201), RX 7000·PRO W7000(gfx1100~1102), PRO W6000·V620(gfx1030), Ryzen AI Max/400/300(gfx1151 등).
- **운영체제·커널**(GPU 계열마다 다름): Ubuntu 26.04.1(GA 7.0)·24.04.5(GA 6.8)·22.04.5(GA 5.15), RHEL 10.x·9.x·8.10, Debian 13·12, Oracle Linux, Rocky 9, SLES 16.x·15.7. Windows 11 25H2(Radeon·Ryzen AI APU), 일부 Radeon은 WSL2.
- **프레임워크**: PyTorch 2.15.0·2.14.0·2.13.0(Python 3.11~3.14), JAX 0.11.2·0.11.1·0.10.2, TensorFlow 2.21·2.20, ONNX Runtime 1.29.0·MIGraphX 2.19.0, vLLM 0.32(PyTorch 2.14.0 필요)·SGLang 0.5.21.
- **드라이버·펌웨어**: amdgpu 31.70.1 권장. 31.70.0에는 Instinct에서 알려진 문제 2건(MI300A Mode2 리셋 타임아웃, AGFHC 하위 테스트 실패)이 있어 31.70.1에서 고쳐졌다. 펌웨어는 MI350 시리즈 01.26.01.06 이상, MI300 시리즈 BKC13.0(IFWI PRD1000A) 이상.
- **가상화·분할**: SR-IOV는 GIM 드라이버 9.4.0.K 필요, KVM·ESXi 패스스루 지원. Instinct 컴퓨트 분할 SPX·DPX·CPX·QPX와 메모리 모드 NPS1·NPS2·NPS4.
- **읽는 법**(문서 안내): ① 장치 계열 선택 ② 해당 GPU의 OS·커널 확인 ③ 드라이버·펌웨어 행으로 버전 정렬 확인 ④ 각주의 알려진 이슈 확인.
- **해석**: 이 버전 숫자들은 작성 시점(2027-01-01)의 문서 스냅숏이다. 이 글을 보는 시점엔 다를 수 있으니 반드시 원문 표를 다시 본다.

## 그림으로 보기
```mermaid
flowchart LR
    G["GPU<br/>예: MI300X gfx942"] --> O["OS·커널"]
    O --> D["amdgpu 드라이버·펌웨어"]
    D --> R["ROCm 버전"]
    R --> F["PyTorch·JAX 버전"]
```

```mermaid
flowchart TB
    Q["설치 전 체크"] --> A["내 GPU가 표에 있나"]
    A --> B["OS·커널이 지원되나"]
    B --> C["드라이버 권장 버전은"]
    C --> E["프레임워크 버전은"]
```

## 예시
- MI300X 서버에서 PyTorch 2.15를 쓰려면 gfx942 지원, 지원 OS(예: Ubuntu 24.04), amdgpu 31.70.1, ROCm 10.2.0 조합을 확인한다.
- 컨테이너를 쓰면 사용자 공간 버전은 이미지가 맞춰 주지만 호스트 드라이버·펌웨어는 표대로 맞춰야 한다([ROCm Docker 환경 구성](#rocm-docker-setup)).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 호환표 | 공식 지원 조합 목록 |
| gfx 코드 | GPU 아키텍처의 컴파일러 타깃 이름 |
| amdgpu 드라이버 | 커널 수준 드라이버 |
| ROCm 런타임 | 사용자 공간 라이브러리·도구 |

## 더 읽을거리
- [ROCm 호환성 매트릭스](https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html) — 원문 표(직접 읽음)
- [ROCm GPU 아키텍처 사양표](https://rocm.docs.amd.com/en/latest/reference/gpu-arch-specs.html)
