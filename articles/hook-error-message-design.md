# 훅 차단 메시지 설계

> 훅이 도구 호출을 막을 때 stderr·이유 문구를 "왜 막혔는지 + 대신 무엇을 하면 되는지"로 써서, 모델이 막다른 길에서 헤매지 않고 대안 경로를 찾게 하는 설계.

## 쉽게 말하면
"출입 금지"라는 팻말만 있으면 사람은 우회로를 찾다 규칙을 어긴다. "공사 중, 3번 게이트 이용"이라고 적혀 있으면 바로 돌아간다. 모델도 이유와 대안이 있으면 같은 막힌 시도를 반복하지 않는다.

## 자세히
(출처: Claude Code 공식 Hooks 문서, Anthropic "Writing tools for agents"를 열어 확인, 2026-12-04. 문구 설계 요령은 이 두 출처의 원칙에서 이끈 제안이다.)
- **전달 경로**: PreToolUse 훅의 종료 코드 2에서는 stderr가 Claude에게 보이는 이유가 되고([종료 코드 2 차단](#exit-code-2-block)), JSON에서는 `permissionDecisionReason`이 이유다([permissionDecision](#permission-decision)). 문서 예시는 `Blocked: rm commands are not allowed` 정도의 짧은 문구다.
- **"구체적이고 실행 가능하게"**: Anthropic의 도구 설계 글은 오류 응답이 불투명한 코드나 트레이스백이 아니라 구체적이고 실행 가능한 수정안을 담으라고 한다([도구 오류 메시지 설계](#tool-error-messages)). 훅 차단 문구도 같은 원칙이다.
- **좋은 문구의 구성(제안)**: ① 무엇이 막혔나 ② 왜 막혔나(정책) ③ 대신 쓸 수 있는 안전한 방법 ④ 예외가 필요하면 누구에게 요청할지.
- **피할 것**: "Denied"만 쓰기, 내부 경로·비밀·스택 트레이스 노출, 모델에게 정책을 우회하는 힌트 주기.
- **반복 시도 방지**: 문구에 "같은 명령을 재시도하지 말 것"을 넣으면 같은 호출의 반복 루프를 줄인다.
- **시험**: 실제 에이전트가 문구를 받고 다음 행동을 올바르게 바꾸는지 평가 과제로 확인한다([실행 기록 분석](#transcript-analysis)).

## 그림으로 보기
```mermaid
flowchart TD
  B["훅이 호출 차단"] --> M{"문구 품질"}
  M -->|"Denied"| X["모델이 변형 시도 반복"]
  M -->|"이유+대안"| Y["안전한 대안 경로로 전환"]
```
```mermaid
flowchart LR
  P["정책: main 직접 push 금지"] --> T["메시지: main에 push 금지 · 작업 브랜치에 push 후 PR 요청"]
```

## 예시
나쁜 예: `echo "Blocked" >&2; exit 2`
좋은 예:
```bash
echo "main 브랜치로 직접 push할 수 없습니다. 작업 브랜치(feature/*)에 push한 뒤 PR을 만드세요. 같은 명령을 다시 시도하지 마세요." >&2
exit 2
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 훅 차단 메시지 | 훅이 막을 때의 안내 문구 |
| [도구 오류 메시지 설계](#tool-error-messages) | 도구 실패 응답의 같은 원칙 |
| [침묵은 승인이 아니다](#silence-is-not-approval) | 아무 말 없을 때의 의미 |
| [종료 코드 2 차단](#exit-code-2-block) | 문구를 전달하는 통로 |

## 더 읽을거리
- [Claude Code Hooks 문서](https://code.claude.com/docs/en/hooks) — exit 2와 stderr(열어서 확인).
- [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) — 구체적·실행 가능한 오류(열어서 확인).
