# dontAsk 모드

> Claude Code의 권한 모드 중 하나로, **확인 창이 뜰 모든 호출을 자동으로 거부**하고, 읽기 전용 작업과 `allow` 규칙·훅이 허용한 것만 묻지 않고 실행한다. 무인 실행에서 "허용한 것만 하고 나머지는 멈추는" 안전한 방식이다.

## 쉽게 말하면
"묻지 마. 미리 적어 둔 일만 하고, 적히지 않은 일은 그냥 안 해." 라고 말한 직원이다. 모르는 일이 생기면 사장님께 묻는 게 아니라 조용히 건너뛴다. 무인 야간 작업에 맞는 성격이다.

## 자세히
(Claude Code 공식 문서 "Permission modes"의 dontAsk 절을 직접 읽었다. 문서 끝 약 3.1만 자는 읽지 못했다.)
- **동작(문서)**: "`dontAsk` 모드를 설정하면 Claude Code는 원래 확인을 요구했을 **모든 도구 호출을 자동 거부**한다." 단 설치한 모드(mod)가 일부 호출을 승인할 수 있다.
- **묻지 않고 실행하는 것**: 작업 디렉터리 안 파일 읽기, 읽기 전용 Bash 명령, `permissions.allow` 규칙이나 `PreToolUse` 훅이 승인한 대부분의 호출.
- **거부되는 것**: 명시적 `ask` 규칙에 걸린 호출, `AskUserQuestion`, 조직이 `ask`로 설정한 커넥터 도구, 사용자 상호작용이 필요한 MCP 도구.
- **allow·훅으로도 승인되지 않는 것**: 치명적 경로 삭제(`rm -rf /`, `rm -rf ~`), 네트워크 경로 읽기, 지원 커넥터로의 첫 파일 전송, MCP 이벤트 구독.
- **클라우드 세션**: `defaultMode: "dontAsk"`를 무시한다.
- **CLI 예(문서)**: `claude -p "run the test suite" --permission-mode dontAsk --allowedTools "Bash(npm test)" "Read"`.
- **bypass와의 차이(해석)**: bypass는 거의 모든 것을 허용(deny·ask·치명 경로 제외), dontAsk는 **허용 목록에 있는 것만 허용**한다. 무인 실행에서 예측 가능한 쪽은 dontAsk다. 단 허용되지 않은 작업은 조용히 거부되므로 로그를 확인해야 한다.

## 그림으로 보기
```mermaid
flowchart TD
  C["도구 호출"] --> A{"읽기 전용 또는 allow·훅이 승인?"}
  A -- 예 --> R["실행"]
  A -- 아니오 --> D["자동 거부<br/>묻지 않음"]
```
```mermaid
flowchart LR
  B["bypassPermissions<br/>거의 다 허용"] --- X["대조"] --- K["dontAsk<br/>허용한 것만 허용"]
```

## 예시
```bash
claude -p "run the test suite" --permission-mode dontAsk --allowedTools "Bash(npm test)" "Read"
```
- 위 명령은 테스트 실행과 파일 읽기만 허용한다. 나머지 시도는 모두 거부된다.
- 교육 활용: CI에서 AI에게 줄 권한을 목록으로 적어 보고 허용·거부 결과를 예측하는 활동.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| dontAsk | 확인 창이 뜰 것은 자동 거부 |
| 기본 모드 | 필요할 때 사용자에게 확인 |
| bypassPermissions | 대부분을 확인 없이 허용 |
| [어떤 모드도 자동 승인하지 않는 행동](#actions-no-mode-auto-approves) | 모든 모드에서 승인 불가한 항목 |

## 더 읽을거리
- [Claude Code — Permission modes](https://code.claude.com/docs/en/permission-modes) — dontAsk 동작과 예(직접 읽음, 마지막 약 3.1만 자 제외).
