# 도구 호출 승인 정책

> 에이전트가 파일 수정·명령 실행 같은 **도구를 호출할 때 어떤 것은 자동 허용하고, 어떤 것은 사람에게 묻고, 어떤 것은 항상 거부할지** 정하는 규칙 체계다. 간접 프롬프트 주입이 성공해도 피해를 줄이는 마지막 방어선이다. (아래는 Claude Code 기준)

## 쉽게 말하면
회사의 **결재 규정**이다. 소액 비품 구매는 알아서(자동 허용), 큰 지출은 팀장 결재(질문), 보안 설비 해체는 누구도 불가(거부). 규정이 너무 빡빡하면 결재 피로로 아무나 도장을 찍고, 너무 느슨하면 사고가 난다.

## 자세히
(출처: Claude Code 공식 문서 "Permission modes"를 열어 확인, 2026-12-03. 문서 뒷부분은 읽지 못했다. 모드와 기본값은 버전별로 바뀐다.)
- **모드(묻지 않고 실행하는 범위)**
  | 모드 | 묻지 않고 하는 일 | 적합한 상황 |
  |---|---|---|
  | `default` | 작업 디렉터리 파일 읽기 등 | 민감한 작업, 낯선 코드 |
  | `acceptEdits` | 읽기, 파일 편집, 흔한 파일 시스템 명령(`mkdir`·`mv`·`rm` 등) | 검토하며 코드 반복 수정 |
  | `plan` | 읽기(와 auto 가능 시 분류기가 승인한 명령) | 바꾸기 전 탐색 |
  | `auto` | 전부, 단 **백그라운드 분류기가 검사** | 긴 작업, 승인 피로 감소 |
  | `dontAsk` | 사전 승인된 도구만, 묻게 될 것은 **거부** | 잠긴 CI·스크립트 |
  | `bypassPermissions` | 전부 | **격리된 컨테이너·VM 한정** |
- **보호 경로**: `.git`, `.claude`, `.vscode`, `.bashrc`, `.npmrc`, `.mcp.json` 등에 쓰기는 `default`·`acceptEdits`에서 묻고, `auto`에서는 분류기로 보내며, `dontAsk`에서는 거부, `bypassPermissions`에서는 허용.
- **auto 모드의 분류기**: 규칙을 먼저 적용하고, 읽기 전용·디렉터리 내 편집은 자동 승인, **나머지는 분류기가 판단**. 기본 차단 예: `curl | bash` 같은 **다운로드 후 실행**, **운영 배포·마이그레이션**, `force push`·`git reset --hard`, `terraform destroy`, **민감 정보를 외부로 전송**, 승인 안 된 PR 머지·CI 검사 비활성화. `Bash(*)` 같은 **광범위한 허용 규칙은 auto 진입 시 제거**되고 `Bash(npm test)` 같은 좁은 규칙은 유지. 연속 3회 또는 세션 총 20회 차단되면 다시 묻기 시작(임계값 조정 불가).
- **bypassPermissions의 경고(문서)**: 승인과 안전 검사를 건너뛰며 **프롬프트 주입이나 의도치 않은 행동에 대한 보호가 없다.** 인터넷이 없는 격리 환경에서만 쓰고, 명시적 `ask` 규칙 등은 여전히 묻고, **deny 규칙은 여전히 차단**한다. root/sudo에서는 샌드박스가 아니면 거부된다.
- **규칙 우선순위**: **deny는 모든 모드에서 차단**, ask는 bypass 외 모든 모드에서 묻고, allow는 사전 승인(auto에서는 임의 코드 실행을 허용하는 것은 제거). 모드가 기준선을 정하고 규칙이 그 위에 겹친다.
- **설정 예**: `{"permissions":{"defaultMode":"acceptEdits","allow":["Bash(npm test)","Read"],"ask":["Bash(git push *)"],"deny":["Bash(rm -rf *)"]}}`
- **설계 요령(일반론)**: 읽기 전용은 넓게 허용, 외부로 나가는 동작·파괴적 동작·비밀 접근은 묻거나 거부, 자주 쓰는 안전한 명령은 좁게 allow. 승인이 너무 잦으면 사람이 내용을 읽지 않고 누르는 **승인 피로**가 생기니 분류기나 샌드박스([네트워크 송신 통제](#network-egress-policy))로 보완.

## 그림으로 보기
```mermaid
flowchart TD
  C["도구 호출"] --> D{"deny 규칙?"}
  D -->|"예"| X["차단"]
  D -->|"아니오"| A{"ask 규칙 또는 모드가 묻는 대상?"}
  A -->|"예"| P["사용자에게 승인 요청"]
  A -->|"아니오"| OK["실행"]
```
```mermaid
flowchart LR
  M1["default: 자주 물음"] --> M2["acceptEdits"] --> M3["auto: 분류기"] --> M4["bypass: 격리 환경만"]
```

## 예시
```json
{"permissions":{"defaultMode":"acceptEdits","allow":["Bash(npm test)","Read"],
 "ask":["Bash(git push *)"],"deny":["Bash(rm -rf *)"]}}
```
교육 활동: 같은 지시("정리해 줘")를 `default`와 `dontAsk`로 실행해 무엇이 묻고 무엇이 거부되는지 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 권한 규칙(allow/ask/deny) | 도구·명령 패턴별 정책 |
| 권한 모드 | 기준선(얼마나 자주 물을지) |
| [PreToolUse 훅](#pretooluse-hook) | 호출 직전 사용자 정의 검사(규칙으로 표현 못 할 것) |
| [사람 승인 게이트](#human-approval-gate) | 워크플로 수준에서 사람 개입 설계 |
| 샌드박스 | 승인과 별개로 실행 환경을 격리 |

## 더 읽을거리
- [Claude Code — Permission modes](https://code.claude.com/docs/en/permission-modes) — 모드 표, auto 분류기, bypass 경고, 규칙 우선순위(열어서 확인, 끝부분 미열람).
