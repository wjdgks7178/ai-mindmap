# bypassPermissions 위험

> Claude Code의 `bypassPermissions` 모드는 **권한 확인과 안전 검사를 거의 모두 꺼서 모든 도구 호출이 즉시 실행**된다(`--dangerously-skip-permissions`와 같음). 컨테이너·VM 같은 격리 환경에서만 써야 한다.

## 쉽게 말하면
건물의 모든 출입문 잠금을 풀고 "직원을 믿고" 일하게 하는 것과 같다. 건물이 외딴 임시 천막(격리 환경)이면 괜찮지만, 회사 본사(내 개인 PC)에서 켜면 실수나 속임수 하나가 곧바로 큰 사고가 된다.

## 자세히
(출처: Claude Code 공식 문서 "Permission modes"를 열어 확인, 앞부분 100,000자까지 읽음. 2026-12-05. 동작은 버전에 따라 바뀔 수 있어 공식 문서로 재확인.)
- **무엇을 끄나**: 권한 프롬프트와 안전 검사. 보호 경로(`.git`, `.claude` 등)에 쓰는 것도 즉시 실행된다.
- **그래도 막히는 것(어떤 모드에서도 자동 승인 안 됨)**: 명시적 *ask* 규칙에 걸린 도구, 조직이 ask로 설정한 커넥터 도구, 사용자 상호작용이 필요한 도구(`AskUserQuestion` 등), 인식된 `rm`·`rmdir` **치명 경로 삭제**, 세션 간 메시지 안전장치, 켜 둔 경우 작업 디렉터리 밖 읽기·쓰기 차단 설정(`permissions.blockReadsOutsideWorkingDirectories`, `blockWritesOutsideWorkingDirectories`).
- **진입 조건**: 실행 중에는 못 들어가고 시작 때 `claude --permission-mode bypassPermissions`(또는 `--dangerously-skip-permissions`)로만 켠다. 처음 시작 시 경고가 뜨고 수락하면 설정에 기록된다.
- **자동 방어**: Linux·macOS에서 root나 `sudo`로는 거부(인식된 샌드박스가 아니면). `--restricted` 모드와 클라우드 세션의 settings `defaultMode: "bypassPermissions"`는 무시·거부.
- **조직 통제**: 관리형 설정에서 `permissions.disableBypassPermissionsMode: "disable"`.
- **문서의 경고**: 인터넷이 없는 컨테이너·VM·dev container 같은 격리 환경에서만 쓰라고 한다.
- **주의(일반론)**: 프롬프트 주입이나 에이전트 실수가 있을 때 사람의 마지막 확인이 없다. 대안으로 [auto 모드 분류기](#auto-mode-classifier)나 규칙 기반 허용 목록이 있다.

## 그림으로 보기
```mermaid
flowchart TD
  M["모드 선택"] --> D["default: 대부분 묻는다"]
  M --> A["auto: 분류기가 심사"]
  M --> B["bypassPermissions: 거의 안 묻는다"]
  B --> S{"격리 환경인가?"}
  S -->|"예 (컨테이너·VM)"| OK["위험 제한됨"]
  S -->|"아니오 (개인 PC)"| R["실수·주입이 곧바로 실행"]
```
```mermaid
flowchart LR
  B["bypassPermissions"] --> L["항상 막힘: ask 규칙, rm 치명 경로, 작업 폴더 밖 차단 설정"]
```

## 예시
```bash
# 격리된 컨테이너 안에서만
docker run --rm -it --network none -v "$PWD":/work -w /work my-claude-image \
  claude --permission-mode bypassPermissions
```
팀 정책: 개발자 PC에는 관리형 설정으로 `disableBypassPermissionsMode`를 걸고, CI의 일회용 컨테이너에서만 허용한다.

## 헷갈리는 것과 비교
| 모드 | 차이 |
|---|---|
| default | 위험한 호출은 사람에게 묻는다 |
| [auto](#auto-mode-classifier) | 모델이 대신 심사 |
| dontAsk | 묻지 않고 자동 거부(허용된 것만 실행) |
| bypassPermissions | 거의 모두 자동 실행(격리 환경 전용) |
| [규칙 우선순위](#permission-rule-precedence) | bypass에서도 ask 규칙은 유지 |

## 더 읽을거리
- [Claude Code — Permission modes](https://code.claude.com/docs/en/permission-modes) — bypassPermissions 조건·경고, 어떤 모드도 자동 승인 안 하는 행동(열어 확인).
