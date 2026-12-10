# SessionStore 어댑터

> 세션 파일은 만든 기기에만 있으므로, **`sessionStore`/`session_store` 어댑터로 transcript를 공유 저장소에 미러링**해 다른 호스트에서 resume한다.

## 쉽게 말하면
일기장을 집 책상에만 두면 다른 곳에서 못 읽는다. 클라우드에 사본을 두면 어디서든 이어 쓸 수 있다.

## 자세히
(Agent SDK 세션 문서 직접 확인.)
- 세션 파일 경로: `~/.claude/projects/<encoded-cwd>/*.jsonl`(`CLAUDE_CONFIG_DIR`이면 그 아래).
- 다른 호스트(CI 작업자, 일회용 컨테이너, 서버리스)에서 resume하려면 ① **세션 저장소 어댑터** ② 세션 파일 이동 ③ 결과를 앱 상태로 잡아 새 세션 프롬프트에 전달(종종 가장 견고).
- 저장소 조회 키는 작업 디렉터리에서 파생되므로 **원래 실행과 같은 `cwd`** 에서 재개한다.
- 세션 목록·메시지 조회 함수: `list_sessions()`, `get_session_messages()`(Python), `listSessions()`(TS).

## 그림으로 보기
```mermaid
flowchart LR
  A["호스트 A 세션"] --> S["SessionStore: 공유 저장소"]
  S --> B["호스트 B에서 resume"]
```

## 예시
CI 작업이 중간에 끊겨도 새 컨테이너에서 같은 세션을 이어서 실행.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SessionStore | 서비스 단위 공유 |
| 파일 이동 | 수동 복사 |

## 더 읽을거리
- [Agent SDK: Work with sessions](https://code.claude.com/docs/en/agent-sdk/sessions) — 직접 읽음.
