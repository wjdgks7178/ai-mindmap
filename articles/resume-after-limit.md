# 한도 후 재개

> 에이전트가 턴·예산 한도(`error_max_turns`, `error_max_budget_usd`)에 걸려 멈췄을 때, 결과에 담긴 `session_id`로 같은 대화를 이어서 한도를 늘려 계속하는 방법.

## 쉽게 말하면
책을 읽다가 시간이 다 되어 책갈피를 꽂아 두고, 다음에 그 책갈피부터 이어 읽는 것과 같다. 처음부터 다시 읽지 않아도 이미 읽은 내용(파일, 분석, 결정)이 기억에 남아 있다.

## 자세히
(Claude Agent SDK "Work with sessions"와 "How the agent loop works" 문서 직접 확인 2026-12.)
- **세션이란**: 에이전트가 일하며 쌓은 대화 이력(프롬프트, 모든 도구 호출·결과, 응답)이다. SDK가 자동으로 디스크에 쓴다. 세션은 **대화**를 보존할 뿐 **파일 시스템**은 보존하지 않는다(파일 변경 되돌리기는 파일 체크포인팅).
- **session_id 얻기**: 결과 메시지(`ResultMessage`)의 `session_id`로, 성공·오류 어느 쪽 결과에도 있다. 한도형 오류 결과에도 있어 재개의 열쇠가 된다([결과 subtype 처리](#result-subtype-handling)).
- **재개 방법**: `resume=<session_id>`(TypeScript는 `resume: sessionId`)와 새 한도로 `query()`를 다시 호출한다. 재개하면 이전 턴의 읽은 파일·분석·결정이 복원된다. 문서가 재개의 대표 이유로 "한도 복구: `error_max_turns`나 `error_max_budget_usd`로 끝났다면 더 높은 한도로 재개"를 든다.
- **단발 query의 예외**: 오류 결과를 낸 뒤 SDK가 예외를 던지므로 **먼저 예외를 잡고** 나서 재개한다.
- **continue vs resume vs fork**: `continue`는 현재 디렉터리의 가장 최근 세션을 이어 가고(ID 추적 불필요), `resume`은 특정 ID를 지정하며, `fork`는 이력을 복사해 새 세션으로 갈라진다(원본은 그대로). 갈라져도 **파일 변경은 공유**되므로 같은 디렉터리의 다른 세션에 영향이 간다.
- **저장 위치와 제약**: 세션은 `~/.claude/projects/<인코딩된 작업 경로>/*.jsonl`에 저장되고, **같은 머신에 파일이 있어야** 재개된다. 다른 호스트(CI, 컨테이너, 서버리스)에서는 `SessionStore` 어댑터로 외부 저장소에 미러링하거나 세션 파일을 옮기거나, 세션 재개에 의존하지 않고 필요한 결과를 앱 상태로 저장해 새 세션 프롬프트로 넘긴다(문서는 마지막 방식이 더 견고한 경우가 많다고 한다).
- **재개 시 비용(비용 문서)**: 재개한 호출의 결과 `total_cost_usd`는 세션의 이전 지출을 포함하고, `max_budget_usd`는 그 호출 자신의 지출만 센다. 합산하면 이중 계산된다([추정 비용과 청구](#cost-estimate-vs-bill)).
- **운영 팁(이 지도의 제안)**: 재개 전에 왜 한도에 닿았는지 확인한다. 같은 맴돌기를 반복하면 한도만 올려도 소용없다. 사람이 결과를 보고 승인한 뒤 재개하는 단계를 둔다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant A as 앱
  participant S as 에이전트 세션
  A->>S: 작업 시작 maxTurns 30
  S-->>A: error_max_turns + session_id
  A->>A: 원인 확인·사람 승인
  A->>S: resume=session_id, maxTurns 60
  S-->>A: success
```
```mermaid
flowchart TD
  L["한도형 결과"] --> I["session_id 저장"]
  I --> R{"같은 머신에 세션 파일?"}
  R -->|예| G["resume"]
  R -->|"아니오"| X["SessionStore·결과를 앱 상태로 전달"]
```

## 예시
코드 정리 에이전트가 `max_turns=30`에서 `error_max_turns`로 끝났다. 로그의 `session_id`를 저장하고 아침에 담당자가 마지막 변경을 훑어본 뒤 `resume=session_id, max_turns=60`으로 이어서 마쳤다(문서의 재개 패턴을 응용한 가상 운영).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 재개(resume) | 특정 세션 ID를 이어 감 |
| continue | 가장 최근 세션을 이어 감 |
| fork | 이력을 복사해 새 갈래 |
| [GraphRecursionError 후 재개](#graph-recursion-error) | LangGraph의 체크포인터 기반 재개 |

## 더 읽을거리
- [Work with sessions (Claude Agent SDK)](https://code.claude.com/docs/en/agent-sdk/sessions) — continue·resume·fork와 한도 후 재개(직접 확인, 1차 출처).
- [How the agent loop works (Claude Agent SDK)](https://code.claude.com/docs/en/agent-sdk/agent-loop) — 결과 subtype과 한도(직접 확인).
