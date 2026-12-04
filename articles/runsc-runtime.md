# runsc 런타임

> gVisor의 실행 파일 `runsc`는 OCI 런타임 역할을 해서, Docker나 containerd·Kubernetes가 컨테이너를 `runc` 대신 gVisor 샌드박스 안에서 돌리게 연결해 주는 어댑터다.

## 쉽게 말하면
컨테이너 도구들은 "컨테이너 실행은 기사님(런타임)에게 맡긴다"는 구조다. 평소 기사님은 `runc`인데, 같은 일을 더 철저한 보안 절차(가짜 커널로 통역)를 거쳐 해 주는 기사님이 `runsc`다. 고객(Docker·쿠버네티스)은 호출 이름만 바꾸면 된다.

## 자세히
(출처: gVisor 공식 문서 Docker·containerd 빠른 시작을 열어 확인, 2026-12-04.)
- **이름**: `runsc` = gVisor의 런타임 바이너리. 컨테이너 안 앱의 시스템 호출을 사용자 공간 커널(Sentry)이 처리한다. 개념은 [gVisor와 Firecracker](#gvisor-firecracker) 참조.
- **Docker 연결**(Docker 17.09.0 이상):
  1. gVisor 설치 후 `sudo runsc install` — Docker 설정에 `runsc` 런타임을 등록(apt/자동 설치 스크립트로 깔았다면 생략 가능)
  2. `sudo systemctl restart docker` — 설치 후 재시작 필수
  3. `docker run --runtime=runsc --rm hello-world`
- **디버깅용 추가 런타임**: `sudo runsc install --runtime runsc-debug -- --debug --debug-log=/tmp/runsc-debug.log --strace --log-packets`.
- **containerd**: `/etc/containerd/config.toml`에 `runtime_type = "io.containerd.runsc.v1"`인 `runsc` 핸들러를 추가하고, `containerd-shim-runsc-v1`이 `PATH`에 있어야 한다. 문서가 최소 containerd 2.0을 안내한다(2026-12-04 확인).
- **Kubernetes**: `RuntimeClass`(`handler: runsc`)를 만들고 파드에 `runtimeClassName: gvisor`. kubeadm 클러스터는 FAQ의 핸들러 절을 확인하라고 경고.
- **검증 주의**: `docker run --runtime=runsc -it ubuntu dmesg`로 확인할 수 있으나 출력은 쉽게 흉내 낼 수 있어 보안 검증 용도로 믿으면 안 된다(문서).

## 그림으로 보기
```mermaid
flowchart TD
  D["Docker / containerd"] --> H{"런타임 선택"}
  H -->|"runc"| R["호스트 커널 직접 사용"]
  H -->|"runsc"| S["gVisor Sentry가 시스템 호출 처리"]
  S --> K["호스트 커널 (좁은 접점)"]
```
```mermaid
flowchart LR
  P["Pod runtimeClassName gvisor"] --> RC["RuntimeClass handler runsc"]
  RC --> CT["containerd runsc 핸들러"]
  CT --> SH["containerd-shim-runsc-v1"]
```

## 예시
```bash
sudo runsc install
sudo systemctl restart docker
docker run --runtime=runsc --rm hello-world
```
에이전트가 만든 코드를 실행하는 서버라면 위 `--runtime=runsc`만 붙여 일반 컨테이너보다 강하게 격리한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| runsc | gVisor용 OCI 런타임(사용자 공간 커널) |
| runc | 기본 OCI 런타임, 호스트 커널 공유 |
| [마이크로 VM](#microvm) | 커널을 통째로 분리하는 VM 방식 |
| [컨테이너 탈출](#container-escape) | runsc가 줄이려는 위협 |

## 더 읽을거리
- [gVisor: Docker Quick Start](https://gvisor.dev/docs/user_guide/quick_start/docker/) — runsc install, --runtime=runsc(열어서 확인).
- [gVisor: containerd Quick Start](https://gvisor.dev/docs/user_guide/containerd/quick_start/) — config.toml, RuntimeClass(열어서 확인).
