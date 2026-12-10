# max_tokens 이어쓰기

> 응답이 `max_tokens`에 걸려 잘리면 **한도를 올리거나 이어서 생성**한다. 구조화 출력(JSON)이 잘리면 파싱 오류가 나므로 특히 점검해야 한다.

## 쉽게 말하면
원고가 지면 한도에서 끊겼을 때 지면을 늘리거나 다음 쪽에 이어 쓰는 것이다.

## 자세히
(Claude 문서 직접 확인.)
- `stop_reason: max_tokens`: 응답이 `max_tokens` 한도에 도달. 문서의 권고: **`max_tokens`를 올리거나 응답을 이어서 생성**.
- 이어 쓰기 방식(일반): 잘린 응답을 어시스턴트 메시지로 붙이고 이어서 요청.
- 비교: `model_context_window_exceeded`는 응답이 컨텍스트 창을 채운 경우로 **잘린 응답으로 취급**.
- [잘림 비율 알림](#truncation-rate-alert)으로 빈도를 모니터링한다.

## 그림으로 보기
```mermaid
flowchart TD
  R["max_tokens 도달"] --> O{"선택"}
  O --> U["한도 올려 재요청"]
  O --> C["이어서 생성"]
```

## 예시
JSON 응답이 중간에 끊기면 한도를 높이거나 필드 수를 줄여 한 번에 끝나게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| max_tokens | 출력 길이 한도 |
| 컨텍스트 초과 | 창이 가득 참 |

## 더 읽을거리
- [Claude Docs: Handling stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 직접 읽음.
