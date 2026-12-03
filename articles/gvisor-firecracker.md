# gVisor와 Firecracker

> AI 에이전트가 만든 코드를 안전하게 돌리려고 쓰는 **두 가지 격리 기술**이다. gVisor는 사용자 공간의 "가짜 리눅스 커널", Firecracker는 초경량 **마이크로 VM**이다. 둘 다 일반 컨테이너보다 호스트와 더 강하게 분리된다.

## 쉽게 말하면
일반 컨테이너는 같은 건물의 칸막이 방이다(건물 설비=호스트 커널을 공유). gVisor는 방마다 **통역사(가짜 커널)**를 두어 건물 설비에 직접 요청이 닿지 않게 하고, Firecracker는 **작은 독채 별장**(VM)을 순식간에 지어 주는 방식이다.

## 자세히
(출처: gVisor 공식 문서, Firecracker 공식 사이트를 열어 확인, 2026-12-03.)
- **gVisor**
  - 사용자 공간에서 돌며 리눅스 인터페이스를 구현하는 **애플리케이션 커널**(Go 언어, 메모리 안전). 앱의 시스템 호출을 가로채 직접 처리한다. 스스로를 "seccomp on steroids"라 부른다.
  - 구성: **Sentry**(커널 기능 구현, 호스트 커널로 시스템 호출을 그대로 넘기지 않음), **Gofer**(파일 접근을 중개, 9P 프로토콜). OCI 런타임 `runsc`로 Docker·Kubernetes와 연결된다.
  - 장점: 고정 오버헤드가 낮고 빠르게 시작. 단점: 모든 시스템 호출·`/proc`·`/sys`가 구현된 것은 아니어서 **호환성이 낮고**, 시스템 호출이 많은 작업은 느릴 수 있다.
- **Firecracker**
  - AWS의 오픈소스(Apache 2.0, Rust). **KVM**으로 마이크로 VM을 만든다. 공식 수치: 부팅 **125ms 미만**, 호스트당 초당 최대 150개 생성, VM당 메모리 오버헤드 **5MiB 미만**.
  - 에뮬레이션 장치가 5개뿐(virtio-net, virtio-block, virtio-vsock, 시리얼 콘솔, 최소 키보드 컨트롤러) → 공격 표면 축소. REST API, 속도 제한, 메타데이터 서비스, 2차 격리용 `jailer`. AWS Lambda의 기반으로 소개된다.
  - 요구: 하드웨어 가상화가 되는 64비트 Intel·AMD·Arm, 게스트 Linux 커널 4.14+.
- **선택 기준(일반론)**: 강한 격리 + 완전한 리눅스 호환이 필요하면 마이크로 VM, 가볍고 컨테이너 생태계에 맞추려면 gVisor. 어느 쪽이든 신뢰할 수 없는 코드에는 일반 컨테이너보다 안전한 선택지다.

## 그림으로 보기
```mermaid
flowchart TD
  subgraph 컨테이너["일반 컨테이너"]
    A1["앱"] --> K1["호스트 커널 공유"]
  end
  subgraph gVisor
    A2["앱"] --> S["Sentry 가짜 커널"]
    S --> K2["제한된 호스트 호출"]
  end
  subgraph Firecracker
    A3["앱"] --> G["게스트 커널"]
    G --> V["KVM 마이크로 VM"]
  end
```
```mermaid
flowchart LR
  AG["에이전트가 만든 코드"] --> SB["샌드박스 선택"]
  SB --> GV["gVisor<br/>빠른 시작·호환성 주의"]
  SB --> FC["Firecracker<br/>VM급 격리·125ms 미만 부팅"]
```

## 예시
- 에이전트가 만든 파이썬 스크립트를 실행하는 서비스: 요청마다 마이크로 VM을 띄우고 끝나면 폐기(일회용 환경).
- Docker에서 gVisor 사용: `docker run --runtime=runsc ...`(runsc 설치 후, 환경에 따라 다름).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 일반 컨테이너 | 호스트 커널 공유, 격리 약함 |
| gVisor | 사용자 공간 커널이 시스템 호출을 대신 처리 |
| Firecracker | KVM 기반 경량 VM, 별도 게스트 커널 |
| 가상 머신(일반) | 장치·부팅이 무거움. Firecracker는 최소화 |
| [샌드박싱](#sandboxing) | 이 기술들이 속한 큰 개념 |

## 더 읽을거리
- [gVisor 문서](https://gvisor.dev/docs/) — Sentry·Gofer·runsc 설명(열어서 확인).
- [Firecracker](https://firecracker-microvm.github.io/) — 마이크로 VM의 수치와 장치 모델(열어서 확인).
