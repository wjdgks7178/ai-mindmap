# 세션은 파일을 보존하지 않는다

> Agent SDK 세션은 **대화 기록만 저장**하고 파일 시스템 상태는 저장하지 않는다. 파일을 되돌리려면 file checkpointing을 쓴다.

## 쉽게 말하면
일기장은 어제 한 말을 기억하지만 방 안의 가구 위치까지 되돌리지는 못한다.

## 자세히
(Agent SDK 세션 문서 직접 확인.)
- "Sessions persist the conversation, not the filesystem." 세션은 프롬프트, 모든 도구 호출과 결과, 응답을 포함한다.
- 에이전트가 만든 파일 변경을 스냅샷·되돌리기하려면 **file checkpointing**을 쓴다.
- resume 후에도 파일은 현재 디스크 상태 그대로이므로, 다른 호스트에서 resume하면 에이전트가 읽었던 파일이 없을 수 있다.
- 상태 비저장 작업은 `persistSession: false`(TS)로 디스크 기록을 막을 수 있다. Python은 `CLAUDE_CODE_SKIP_PROMPT_HISTORY` 환경 변수.

## 그림으로 보기
```mermaid
flowchart LR
  S["세션"] --> C["대화 기록: 보존"]
  S -.-> F["파일 시스템: 보존 안 됨"]
```

## 예시
다른 컨테이너에서 resume할 때 코드 저장소도 같은 커밋으로 체크아웃해 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 세션 | 대화 기록 |
| 체크포인트 | 파일 변경 |

## 더 읽을거리
- [Agent SDK: Work with sessions](https://code.claude.com/docs/en/agent-sdk/sessions) — 직접 읽음.
