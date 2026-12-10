# 세션 fork

> `fork_session`(Python)/`forkSession`(TS)은 **기존 세션의 기록을 복사해 새 세션**을 만들고 원본은 그대로 둔다.

## 쉽게 말하면
게임에서 세이브 파일을 복사해 다른 선택지를 시험하는 것과 같다. 원래 세이브는 안 바뀐다.

## 자세히
(Agent SDK 세션 문서 직접 확인.)
- `resume=session_id`와 `fork_session=True`를 함께 주면 원본 대화 복사본으로 시작하는 새 세션 ID가 생긴다. 원본 ID와 기록은 변하지 않는다.
- 예: JWT 방향 분석 세션에서 OAuth2 대안을 별도로 탐색.
- **주의**: fork는 대화 기록만 분기하며 **파일은 분기하지 않는다**. 포크한 에이전트가 파일을 고치면 같은 디렉터리의 다른 세션에도 보인다. 파일 변경은 file checkpointing으로 되돌린다.
- continue(가장 최근 세션)·resume(특정 ID)과 구분: continue/resume은 기존 세션에 이어 쓰고 fork는 갈라진다.

## 그림으로 보기
```mermaid
flowchart TD
  O["원본 세션"] --> F["fork: 새 세션 ID"]
  O --> C["원본에 계속 이어가기"]
  F --> D["다른 방향 탐색"]
```

## 예시
OAuth2 시험은 포크에서, JWT 본선은 원본 세션에서 병행.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| continue | 최근 세션 이어쓰기 |
| resume | 지정 ID 이어쓰기 |
| fork | 복사본으로 분기 |

## 더 읽을거리
- [Agent SDK: Work with sessions](https://code.claude.com/docs/en/agent-sdk/sessions) — 직접 읽음.
