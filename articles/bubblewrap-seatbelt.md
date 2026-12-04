# bubblewrap·seatbelt

> bubblewrap(Linux)과 seatbelt(macOS)는 운영체제 수준에서 프로세스의 파일·네트워크 접근을 제한하는 샌드박스 기능이다. Claude Code의 샌드박스가 이 둘로 구현된다.

## 쉽게 말하면
컴퓨터 전체를 쓰게 두지 않고 "이 작업 폴더 안에서만 놀아라, 인터넷은 허락된 곳만"이라는 울타리를 OS가 쳐 주는 것이다. 에이전트가 실행한 하위 프로그램도 같은 울타리 안에 갇힌다.

## 자세히
(출처: Anthropic Engineering "Making Claude Code more secure and autonomous with sandboxing"을 열어 확인, 2026-12-04.)
- **구현**: 글에 따르면 샌드박스는 Linux에서는 **bubblewrap**, macOS에서는 **seatbelt** 같은 OS 수준 기능으로 파일시스템·네트워크 격리를 강제하고, 명령이 만든 하위 프로세스까지 포함한다.
- **두 격리가 모두 필요한 이유(글)**: 네트워크 격리가 없으면 탈취된 에이전트가 SSH 키 같은 민감 파일을 밖으로 빼낼 수 있고, 파일시스템 격리가 없으면 샌드박스를 벗어나 네트워크에 접근할 수 있다.
- **파일시스템**: 지정한 디렉터리만 접근·수정 가능 — 프롬프트 인젝션을 당한 Claude가 시스템 파일을 바꾸는 것을 막는다.
- **네트워크**: 샌드박스 밖의 프록시가 도메인 허용 목록을 적용하고, 새 도메인은 사용자 확인을 요청한다([도메인 허용 목록 프록시](#domain-allowlist-proxy)).
- **효과**: Anthropic 내부 사용에서 권한 확인 창이 84% 줄었다고 한다(글의 주장).
- **공개**: 샌드박스 런타임을 오픈소스 리서치 프리뷰로 공개했다.
- **웹 버전**: 깃 인증 정보는 샌드박스 밖에 두고 맞춤 프록시가 범위가 제한된 자격 증명과 깃 작업(예: 지정 브랜치로만 push)을 확인한 뒤 실제 토큰을 붙여 GitHub에 전달한다.
- **다른 방식과의 차이**: 컨테이너 런타임 격리([runsc](#runsc-runtime))나 VM([마이크로 VM](#microvm))과 달리 호스트 OS 기능으로 가볍게 프로세스를 가둔다.

## 그림으로 보기
```mermaid
flowchart TD
  A["에이전트 명령과 하위 프로세스"] --> S["OS 샌드박스<br/>Linux: bubblewrap / macOS: seatbelt"]
  S --> F["파일: 지정 폴더만"]
  S --> N["네트워크: 프록시 경유만"]
```
```mermaid
flowchart LR
  I["프롬프트 인젝션 성공"] --> Q{"격리"}
  Q -->|"파일 격리 없음"| E1["시스템 파일 수정, 샌드박스 탈출"]
  Q -->|"네트워크 격리 없음"| E2["SSH 키 유출"]
  Q -->|"둘 다 있음"| OK["피해 한정"]
```

## 예시
Claude Code에서 `/sandbox` 설정으로 샌드박스 모드를 켜면(제품 기능 이름·옵션은 버전별로 다르니 공식 문서 확인), 프로젝트 폴더 밖 쓰기와 허용되지 않은 도메인 접속이 막히고 새 도메인은 허락을 묻는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| bubblewrap·seatbelt | 호스트 OS의 가벼운 프로세스 격리 |
| [seccomp](#syscall-filtering-seccomp) | 시스템 호출을 걸러 내는 하위 기술 |
| [마이크로 VM](#microvm) | 별도 커널의 VM 격리 |
| [데이터 유출](#data-exfiltration) | 네트워크 격리가 막으려는 위협 |

## 더 읽을거리
- [Making Claude Code more secure and autonomous (Anthropic)](https://www.anthropic.com/engineering/claude-code-sandboxing) — 샌드박스 설계·84% 수치(열어서 확인).
