# stop_details 범주

> `refusal`일 때 **`stop_details`가 어떤 정책 범주 때문에 거절됐는지** 알려 준다. 다른 stop_reason에서는 `null`이다.

## 쉽게 말하면
거절 쪽지에 "신원 확인 필요"처럼 사유 칸이 있어야 다음 조치를 정할 수 있다.

## 자세히
(Claude 문서 직접 확인. 구체적인 범주 목록은 읽은 범위에 없다.)
- 거절은 **HTTP 200의 정상 응답**이며 오류가 아니다.
- `stop_details`는 거절을 일으킨 정책 범주를 식별한다. 이 필드는 `refusal` 외에는 `null`.
- 대체 모델로 같은 요청을 재시도하면 응답을 받을 수 있는 경우가 많다(서버 측 또는 클라이언트 측 폴백). Haiku 5.5는 서버 측 폴백이 없어 클라이언트 측 폴백을 쓴다.
- `reasoning_extraction` 범주 거절은 모델을 바꾸지 말고 **프롬프트를 바꿔야** 한다.
- 범주별 상세 목록은 뒷부분 문서에서 확인해야 한다(이 글은 미확인).

## 그림으로 보기
```mermaid
flowchart TD
  R["refusal"] --> D["stop_details 확인"]
  D -->|reasoning_extraction| P["프롬프트 수정"]
  D -->|그 외| F["대체 모델 재시도"]
```

## 예시
```python
if response.stop_reason == "refusal":
    print(response.stop_details)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| stop_details | 거절 정책 범주 |
| stop_reason | 종료 사유 전체 |

## 더 읽을거리
- [Claude Docs: Handling stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 2026-12-10 기준 앞부분 직접 읽음(뒤 약 25,000자 미확인).
