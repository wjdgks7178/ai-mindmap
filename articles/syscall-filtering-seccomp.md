# seccomp 시스템 호출 필터

> 리눅스 프로세스가 호출할 수 있는 시스템 호출(syscall)을 BPF 필터로 허용·차단·종료시키는 커널 기능. 컨테이너와 샌드박스가 공격 표면을 줄이는 기본 도구다.

## 쉽게 말하면
앱이 커널에 하는 요청은 "문 열어 주세요" 같은 신청서다. seccomp는 접수 창구에 규칙표를 걸어 "이 신청서는 받고, 저 신청서는 거절하고, 이건 즉시 경찰 호출"을 정한다. 앱이 해킹당해도 쓸 수 있는 신청서가 적으면 피해가 제한된다.

## 자세히
(출처: Linux 커널 문서 "Seccomp BPF"를 열어 확인, 2026-12-04.)
- **작동**: 프로세스가 `prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, prog)` 또는 `seccomp()`로 BPF 프로그램을 설치한다. 필터는 시스템 호출 번호와 레지스터 인자 등(`struct seccomp_data`)을 보고 결정한다. 필터는 자식 프로세스(fork·clone·execve)에 상속되고 여러 겹으로 쌓을 수 있다.
- **전제**: 먼저 `PR_SET_NO_NEW_PRIVS`를 켜거나 네임스페이스 안에서 `CAP_SYS_ADMIN`이 있어야 한다. 아니면 `-EACCES`. 권한 높은 자식에게 필터가 씌워지는 것을 막기 위함.
- **동작 종류(강한 순)**: KILL_PROCESS/KILL_THREAD → TRAP(SIGSYS) → ERRNO(지정 오류 반환) → USER_NOTIF(감독자에게 위임) → TRACE → LOG → ALLOW. 여러 필터가 걸리면 가장 엄격한 동작이 이긴다.
- **한계**: BPF는 포인터를 따라가 값을 볼 수 없어 TOCTOU 문제는 피하지만, 경로 문자열 같은 인자는 검사할 수 없다. 문서는 seccomp를 "샌드박스 개발자를 위한 도구"라며 완전한 샌드박스가 아니라고 하고, 다른 하드닝·LSM과 함께 쓰라고 한다. 아키텍처 값을 항상 확인해야 하고(번호가 호출 규약마다 다름), `ptrace` 허용은 탈출을 부를 수 있다.
- **쓰임**: Firecracker가 스레드별 seccomp 필터를 자동 설치한다([마이크로 VM](#microvm)). gVisor는 스스로를 "seccomp on steroids"라 부른다([gVisor와 Firecracker](#gvisor-firecracker)).

## 그림으로 보기
```mermaid
flowchart TD
  A["앱의 시스템 호출"] --> F{"seccomp 필터"}
  F -->|"허용 목록"| K["커널 실행"]
  F -->|"ERRNO"| E["오류 반환, 실행 안 함"]
  F -->|"KILL"| X["프로세스 종료 SIGSYS"]
```
```mermaid
flowchart LR
  P["부모 필터"] --> C["자식 상속"]
  C --> N["추가 필터 겹쳐 쌓기"]
  N --> R["가장 엄격한 동작 적용"]
```

## 예시
컨테이너에서 `docker run --security-opt seccomp=profile.json ...`처럼 프로필을 줄 수 있다(Docker는 기본 프로필을 제공). 에이전트 코드 실행기는 네트워크·`mount` 관련 호출을 ERRNO로 막아 피해 범위를 줄인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| seccomp | 시스템 호출 수준의 필터 |
| 네임스페이스·cgroup | 보이는 자원·사용량을 분리·제한 |
| [runsc 런타임](#runsc-runtime) | 호출을 사용자 공간 커널이 대신 처리 |
| [컨테이너 탈출](#container-escape) | 필터가 줄이려는 위협 |

## 더 읽을거리
- [Seccomp BPF 커널 문서](https://www.kernel.org/doc/html/latest/userspace-api/seccomp_filter.html) — 설치·동작·한계(열어서 확인).
- [Firecracker design.md](https://github.com/firecracker-microvm/firecracker/blob/main/docs/design.md) — 스레드별 seccomp 사용(열어서 확인).
