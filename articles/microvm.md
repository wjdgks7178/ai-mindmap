# 마이크로 VM

> 불필요한 장치를 거의 다 뺀 아주 가벼운 가상 머신. 일반 VM의 강한 격리(게스트가 자기 커널을 가짐)를 유지하면서 컨테이너처럼 빠르게 켜지도록 만든 것으로, Firecracker가 대표적이다.

## 쉽게 말하면
일반 VM이 풀옵션 호텔 객실이라면 마이크로 VM은 침대와 문만 있는 캡슐이다. 객실 수십 개를 순식간에 열 수 있고, 옆 캡슐과는 벽(커널)이 따로라서 안전하다. 에이전트가 짠 코드를 한 번 돌리고 버리는 용도에 잘 맞는다.

## 자세히
(출처: Firecracker 공식 사이트와 design.md를 열어 확인, 2026-12-04. 수치는 공식 홍보 문구이며 환경에 따라 다르다.)
- **Firecracker**: 보안이 중요한 멀티테넌트 컨테이너·함수 워크로드를 위한 오픈소스(Apache 2.0, Rust) 가상화 기술. QEMU의 대안. 사용자 공간에서 돌며 리눅스 **KVM**으로 VM을 만든다.
- **공식 수치(사이트)**: 부팅 125ms 미만, VM당 메모리 오버헤드 5MiB 미만, 호스트당 초당 최대 150개 생성.
- **최소 장치 모델**: virtio-net, virtio-block, virtio-vsock, 시리얼 콘솔, 종료 신호용 최소 키보드 컨트롤러. 그만큼 공격 표면이 작다. (design.md는 부팅·메모리 수치를 따로 명시하지 않는다.)
- **격리 겹겹**: ① KVM 경계 ② 스레드별 seccomp 필터 ③ `jailer`(cgroup·namespace·chroot, 권한 강등 뒤 실행). vCPU 스레드는 처음부터 악의적이라고 가정한다. Firecracker는 네트워크 필터링을 하지 않으므로 외부 송신 필터는 호스트가 맡는다.
- **프로세스 모델**: Firecracker 프로세스 하나가 마이크로 VM 하나. REST 제어 API, 속도 제한기, 메타데이터 서비스(MMDS) 제공.
- **사용처(사이트)**: AWS Lambda 기반, 그 밖에 E2B, Fly.io, Koyeb, Northflank, Kata Containers 등.
- **gVisor와의 차이**: gVisor는 호스트 커널 위에 가짜 커널을 두고, 마이크로 VM은 게스트가 진짜 자기 커널을 가진다.

## 그림으로 보기
```mermaid
flowchart TD
  H["호스트 리눅스 + KVM"] --> J["jailer: cgroup·namespace·chroot"]
  J --> F["Firecracker 프로세스 (VMM)"]
  F --> G["마이크로 VM: 게스트 커널 + 앱"]
  F --> D["virtio-net · block · vsock"]
```
```mermaid
flowchart LR
  C["컨테이너: 호스트 커널 공유"] -->|"격리 약함 · 빠름"| X["선택"]
  S["gVisor: 사용자 공간 커널"] -->|"중간"| X
  M["마이크로 VM: 전용 커널"] -->|"격리 강함 · 비교적 빠름"| X
```

## 예시
AI 코딩 에이전트 서비스가 요청마다 마이크로 VM을 새로 띄워 사용자 코드를 실행하고 결과를 받은 뒤 VM을 폐기한다(E2B 같은 샌드박스 서비스가 이 방식을 쓴다고 Firecracker 사이트가 소개).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 마이크로 VM | 커널까지 분리하는 경량 VM |
| 일반 VM(QEMU) | 장치가 많아 무겁고 표면이 넓음 |
| [runsc 런타임](#runsc-runtime) | gVisor 방식 컨테이너 격리 |
| [KVM](#kvm) | 마이크로 VM이 기대는 리눅스 가상화 기능 |
| [컨테이너 탈출](#container-escape) | 공유 커널을 노리는 공격 |

## 더 읽을거리
- [Firecracker 공식 사이트](https://firecracker-microvm.github.io/) — 수치·사용처(열어서 확인).
- [Firecracker design.md](https://github.com/firecracker-microvm/firecracker/blob/main/docs/design.md) — 장치 모델·위협 격리 계층(열어서 확인).
