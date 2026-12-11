# 추출 시 거절·잘림 처리

> 구조화 출력은 스키마 준수를 거의 보장하지만, **`stop_reason`이 `refusal`이거나 `max_tokens`이면 출력이 스키마와 어긋날 수 있다.** 파싱 전에 `stop_reason`을 먼저 확인하고 각각 다르게 재요청·처리하는 설계가 필요하다.

## 쉽게 말하면
택배 상자에 "항상 3칸 서식으로 채워 주세요"라고 해도, 직원이 일을 거절했거나(안전상 이유) 종이가 모자라 중간에 끊겼다면(분량 제한) 서식은 반쯤 빈 채로 온다. 받는 쪽은 상자를 열기 전에 먼저 "정상 완료" 딱지를 확인해야 한다.

## 자세히
(Anthropic Structured outputs 문서 "Invalid outputs" 절 기준)
- **거절(`stop_reason: "refusal"`)**: 안전상 이유로 거절하면 HTTP 200 상태이고, 생성된 토큰은 **과금**되며, 거절 메시지가 스키마 제약보다 우선하므로 출력이 스키마와 맞지 않을 수 있다.
  - 팁(문서): 모델의 사고·단계별 추론을 달라는 필드가 `reasoning_extraction` 거절을 부를 수 있다 → 긴 추론 대신 **짧은 설명** 필드를 요청한다.
- **토큰 한도(`stop_reason: "max_tokens"`)**: 출력이 잘려 불완전하고 스키마와 안 맞을 수 있다. 문서의 처방은 `max_tokens`를 높여 **재요청**.
- **대소문자 함정**: `enum`·`const` 문자열의 대소문자는 보장되지 않아 `"Conversation Topic 3"`처럼 첫 글자 대문자가 다르게 올 수 있다(오류도 `stop_reason`도 없음). **대소문자 무시 비교**를 하고, 대소문자만 다른 enum 값은 피한다.
- **속성 순서**: 출력 순서가 중요하면 모든 속성을 required로 두거나 재정렬을 고려한다(문서 언급).
- **처리 설계(일반 패턴)**: ① 응답 수신 → `stop_reason` 확인 ② `end_turn` 정상 → 파싱·검증 ③ `max_tokens` → 한도 늘려 재시도(상한 설정) ④ `refusal` → 재시도하지 말고 로그·사람 검토 큐로 ⑤ 모든 분기에서 원문 보관. 재시도는 최대 횟수를 둔다.

## 그림으로 보기
```mermaid
flowchart TB
    R["응답 수신"] --> S{"stop_reason"}
    S -->|end_turn| P["파싱·검증"]
    S -->|max_tokens| T["max_tokens 올려 재요청<br/>횟수 제한"]
    S -->|refusal| H["재시도 금지<br/>로그·사람 검토"]
    P --> OK["저장"]
    T --> R
```

## 예시
```python
resp = client.messages.create(...)
if resp.stop_reason == "refusal":
    queue_for_review(resp)
elif resp.stop_reason == "max_tokens":
    retry_with_larger_limit()
else:
    data = json.loads(resp.content[0].text)
    topic = data["topic"].lower()   # enum 대소문자 방어
```

## 헷갈리는 것과 비교
| 상황 | 증상 | 처리 |
|---|---|---|
| refusal | 200 OK, 과금, 스키마 불일치 가능 | 재시도하지 않고 검토 |
| max_tokens | 잘린 JSON | 한도↑ 재요청 |
| enum 대소문자 | 오류 없음 | 대소문자 무시 비교 |
| [내용 오류](#extraction-validation-checks) | 스키마는 맞지만 값이 틀림 | 검증 규칙 |

## 더 읽을거리
- [Anthropic: Structured outputs — Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — refusal·max_tokens·enum 대소문자(해당 절 열어서 읽음)
