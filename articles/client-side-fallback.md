# 클라이언트 측 폴백

> `refusal` 응답을 받으면 **앱이 직접 다른 모델로 같은 요청을 재시도**하는 방식. Haiku 5.5처럼 서버 측 폴백이 없는 모델에서 필요하다.

## 쉽게 말하면
한 직원이 못 하겠다고 하면 다른 직원에게 같은 일을 맡기는 것을 담당자(앱)가 직접 하는 것이다.

## 자세히
(Claude 문서 직접 확인.)
- 문서: 거절은 HTTP 200 정상 응답이며, **같은 요청을 다른 Claude 모델로 재시도**하면 응답을 받는 경우가 많다(서버 측 또는 **클라이언트 측 폴백**).
- **Claude Haiku 5.5는 서버 측 폴백이 없으므로** 클라이언트 측 폴백을 쓴다.
- `reasoning_extraction` 범주 거절은 모델을 바꾸지 말고 **프롬프트를 바꾼다**.
- 폴백 응답은 모델이 달라 품질·비용이 다를 수 있다([폴백 후 품질 점검](#fallback-quality-check)).

## 그림으로 보기
```mermaid
flowchart TD
  R["refusal"] --> D{"stop_details"}
  D -->|reasoning_extraction| P["프롬프트 수정"]
  D -->|그 외| F["다른 모델로 재시도"]
```

## 예시
```python
if resp.stop_reason == "refusal":
    resp = client.messages.create(model=fallback_model, ...)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 서버 측 폴백 | 플랫폼이 처리 |
| 클라이언트 측 폴백 | 앱이 재시도 |

## 더 읽을거리
- [Claude Docs: Handling stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 직접 읽음.
