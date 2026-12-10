# 서버 도구 루프 한도

> 웹 검색 같은 **서버 도구가 서버 쪽 반복 한도(기본 10회)에 닿으면 `pause_turn`** 으로 멈추며, 응답을 돌려보내 이어가야 한다.

## 쉽게 말하면
비서가 한 번에 열 군데까지만 조사하고 "여기까지 했습니다, 계속할까요?"라고 보고하는 것이다.

## 자세히
(Claude 문서 직접 확인.)
- `pause_turn`: 서버 도구 루프가 **반복 한도(기본 10)** 에 도달. 응답 `content`를 그대로 어시스턴트 메시지로 붙여 **같은 `tools`로 재요청**한다(추가 사용자 메시지 없음).
- 아직 결과가 없는 `server_tool_use` 블록도 포함해 보낸다. `container`가 있으면 ID를 돌려보내 같은 턴의 파일을 유지한다.
- 무한 루프를 막으려면 재시도 횟수 상한(예: 5)을 둔다([pause_turn 처리](#pause-turn-handling)).

## 그림으로 보기
```mermaid
flowchart LR
  S["서버 도구 반복"] --> L{"10회 도달?"}
  L -->|예| P["pause_turn"]
  P --> R["content 붙여 재요청"]
```

## 예시
리서치 질문에서 pause_turn이 두 번 나오면 두 번 이어서 호출해 최종 답을 받는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| pause_turn | 서버 루프 한도 |
| max_tokens | 출력 한도 |

## 더 읽을거리
- [Claude Docs: Handling stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 직접 읽음.
