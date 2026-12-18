# 프롬프트 기반 훅

> Claude Code의 **훅**을 셸 명령 대신 **Claude 모델의 판단**으로 실행하는 방식(`type: "prompt"`). 정규식·종료 코드로 못 가르는 "이 작업이 정말 끝났나?", "이 명령이 위험한가?" 같은 판단을 모델이 `{"ok": true/false, "reason": "…"}` JSON 하나로 답한다.

## 쉽게 말하면
공항 보안검색대에서 **금속탐지기(명령 훅)**는 금속이 있으면 무조건 울린다. **보안요원의 눈썰미(프롬프트 훅)**는 "이 짐은 의심스럽다"처럼 규칙으로 쓰기 어려운 판단을 한다. 대신 눈썰미는 느리고 가끔 틀린다.

## 자세히
(Claude Code 문서 *Automate actions with hooks* 가이드, 직접 읽음)
- **동작**: 셸을 실행하는 대신 **프롬프트와 훅 입력 데이터를 Claude 모델에 보내** 결정을 받는다. `model` 필드로 다른 모델 지정 가능(기본은 백그라운드 기능용 모델). 입력 JSON은 프롬프트의 `$ARGUMENTS` 자리에 들어간다. 기본 시간 제한 30초(`timeout`으로 변경).
- **모델의 유일한 임무**는 JSON 반환이다.
  - `"ok": true` → 훅이 없었을 때처럼 진행(권한 창은 그대로 뜬다).
  - `"ok": false` → 이벤트별로 다르다.
    - `Stop`·`SubagentStop`: `reason`이 Claude에게 돌아가 **계속 일한다**. 절대 충족 못 할 조건이면 `"impossible": true`로 멈춤을 허용.
    - `PreToolUse`: 도구 호출 거부, 기본은 턴이 끝나고 경고가 표시. `continueOnBlock: true`면 `reason`을 도구 오류로 돌려 Claude가 고쳐 계속.
    - `PostToolUse`: 기본 턴 종료, `continueOnBlock: true`면 이유를 돌려주고 계속.
    - `PostToolBatch`·`UserPromptSubmit`·`UserPromptExpansion`: 턴 종료 + 경고.
- **에이전트 훅(`type: "agent"`)과 구분**: 프롬프트 훅은 **LLM 호출 한 번**으로 입력만 보고 판단. 에이전트 훅은 서브에이전트를 띄워 파일을 읽고 명령을 실행해 실제 코드 상태를 검증한다(최대 50 도구 턴, 실험적). 입력 데이터만으로 결정되면 프롬프트 훅, 코드베이스 상태 확인이 필요하면 에이전트 훅.
- **언제 쓰나(해석)**: 규칙이 모호하거나 문맥 판단이 필요할 때. 결정 가능한 규칙(특정 경로 차단, `rm` 금지)은 **명령 훅이 더 빠르고 싸고 결정적**이다. 모델 판단은 비용·지연·오판 가능성이 있다.

## 그림으로 보기
```mermaid
flowchart LR
    E["이벤트 발생<br/>예: Stop"] --> H["훅 입력 JSON"] --> M["Claude 모델에 프롬프트 전송"]
    M --> J{"ok?"}
    J -- true --> GO["정상 진행"]
    J -- false --> R["reason을 Claude에게 반환<br/>계속 작업"]
```
```mermaid
flowchart TD
    Q["필요한 판단은?"] --> A{"규칙으로 쓸 수 있나?"}
    A -- 예 --> C["명령 훅"]
    A -- 아니오 --> B{"코드 상태를 직접 봐야 하나?"}
    B -- 아니오 --> P["프롬프트 훅"]
    B -- 예 --> G["에이전트 훅"]
```

## 예시
```json
{
  "hooks": {
    "Stop": [
      { "hooks": [ {
        "type": "prompt",
        "prompt": "요청된 작업이 모두 끝났는지 확인해라. 아니면 {\"ok\": false, \"reason\": \"남은 일\"} 로 답해라."
      } ] }
    ]
  }
}
```
Claude가 "다 했어요" 하고 멈추려 할 때 모델이 대화를 보고 남은 일이 있으면 되돌려 보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 명령 훅 | 셸 스크립트·종료 코드. 결정적이고 싸다 |
| 에이전트 훅 | 도구를 쓰는 서브에이전트가 검증. 느리고 실험적 |
| [Stop 훅 완료 게이트](#stop-hook-gate) | 같은 Stop 이벤트에 명령·프롬프트 중 어느 훅을 달지의 선택 |
| [LLM 심판](#llm-as-judge) | 평가에서 모델이 채점. 프롬프트 훅은 실행 중 흐름 제어에 쓰는 모델 판단 |

## 더 읽을거리
- [Automate actions with hooks (Claude Code 문서)](https://code.claude.com/docs/en/hooks-guide) — 프롬프트·에이전트 훅 절, `ok`/`reason` 규칙(직접 읽음).
- [Hooks reference](https://code.claude.com/docs/en/hooks) — PreToolUse 거부 방식(종료 코드 2·permissionDecision), 일부만 읽음.
