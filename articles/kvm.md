# KVM

> Linux 커널에 들어 있는 가상화 기능(Kernel-based Virtual Machine). 프로그램이 `/dev/kvm`을 통해 CPU 하드웨어 가상화를 이용해 가상 머신을 만들고 돌리게 해 준다. Firecracker·QEMU 같은 도구가 이 위에서 동작한다.

## 쉽게 말하면
KVM은 "가상 컴퓨터를 만들 수 있는 공구함"을 커널이 제공하는 것이다. 공구함 자체는 방을 지어 주지 않고, Firecracker나 QEMU 같은 시공사(사용자 공간 프로그램)가 공구를 써서 방(VM)을 짓는다.

## 자세히
(출처: Linux 커널 문서 "The Definitive KVM API Documentation"을 열어 확인, 2026-12-04. 문서 앞부분 약 100,000자까지 읽음.)
- **인터페이스**: 파일 디스크립터와 `ioctl` 중심. `/dev/kvm`을 열면 KVM 서브시스템 핸들을 얻는다.
- **ioctl 3단계**: ① 시스템(`/dev/kvm`): 전역 속성 조회·VM 생성 ② VM fd: 메모리 배치 등 VM 전체 속성, vCPU·장치 생성 ③ vCPU fd: 가상 CPU 하나를 제어.
- **기본 흐름**
  1. `/dev/kvm`을 열고 `KVM_GET_API_VERSION`이 12가 아니면 중단
  2. `KVM_CREATE_VM` — 새 VM은 vCPU도 메모리도 없다
  3. `KVM_SET_USER_MEMORY_REGION`으로 게스트 메모리 지정
  4. `KVM_CREATE_VCPU`
  5. vCPU에서 `KVM_RUN` — 게스트 코드 실행, 입출력 등으로 빠져나오면 사용자 공간이 처리
- **제약**: VM ioctl은 VM을 만든 프로세스에서만. vCPU ioctl은 만든 스레드에서. fd를 `fork`·`dup`로 공유하는 것은 권장하지 않는다. ABI는 Linux 2.6.22부터 안정적이라 선택 기능은 `KVM_CHECK_EXTENSION`으로 조회한다.
- **역할 분담**: CPU·메모리 가상화는 KVM(하드웨어 지원), 장치 에뮬레이션은 사용자 공간 VMM. Firecracker는 장치를 최소화해 이 구조를 가볍게 쓴다([마이크로 VM](#microvm)).
- **전제**: 하드웨어 가상화 지원 CPU 필요(Firecracker 사이트: Intel·AMD·Arm 64비트). 클라우드 VM 안에서는 중첩 가상화 허용 여부를 확인해야 한다.

## 그림으로 보기
```mermaid
flowchart TD
  A["사용자 공간 VMM (Firecracker 등)"] -->|"ioctl"| K["/dev/kvm"]
  K --> V["VM: 메모리 영역"]
  V --> C["vCPU"]
  C -->|"KVM_RUN"| G["게스트 코드 실행"]
  G -->|"장치 접근 등으로 exit"| A
```
```mermaid
sequenceDiagram
  participant P as VMM
  participant K as KVM
  P->>K: KVM_CREATE_VM
  P->>K: KVM_SET_USER_MEMORY_REGION
  P->>K: KVM_CREATE_VCPU
  loop 실행
    P->>K: KVM_RUN
    K-->>P: exit(입출력 등)
  end
```

## 예시
리눅스에서 `ls -l /dev/kvm`으로 KVM 사용 가능 여부를 확인한다. 파일이 없거나 권한이 없으면 마이크로 VM 샌드박스를 직접 돌릴 수 없다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| KVM | 커널의 가상화 기능 |
| QEMU·Firecracker | KVM을 쓰는 사용자 공간 VMM |
| [마이크로 VM](#microvm) | KVM 위에서 장치를 최소화한 VM |
| [runsc 런타임](#runsc-runtime) | VM이 아닌 사용자 공간 커널 방식 |

## 더 읽을거리
- [Linux KVM API 문서](https://docs.kernel.org/virt/kvm/api.html) — ioctl 3단계와 기본 흐름(앞부분만 열어 확인).
- [Firecracker 공식 사이트](https://firecracker-microvm.github.io/) — KVM을 사용하는 마이크로 VM(열어서 확인).
