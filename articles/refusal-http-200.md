# 거절은 HTTP 200

> Claude API에서 스트리밍 안전 분류기가 응답을 막으면 **오류가 아니라 정상(HTTP 200) 응답**으로 오고 `stop_reason`이 `"refusal"`이다. 그래서 오류율만 보는 모니터링에는 안 잡힌다.

## 쉽게 말하면
우체국 창구가 "이 소포는 받을 수 없습니다"라고 정중하게 돌려주는 상황이다. 전산에는 "처리 완료"로 기록되므로, "오류 건수"만 세는 통계로는 반려가 몇 건인지 알 수 없다.

## 자세히
Anthropic *Handle streaming refusals*(platform.claude.com, 열람 2026-12):
- **응답 형식**: Claude 4 이후 모델에서 스트리밍 분류기가 개입하면 스트림이 `stop_reason: "refusal"`로 끝나고, `stop_details`(`type`, `category`, `explanation`)가 `message_delta` 이벤트에 온다. `category`·`explanation`은 **null일 수 있으므로** `stop_reason`이나 `stop_details.type`으로 분기하고, null일 때는 자체 안내 문구를 둔다.
- **마이그레이션 노트(문서)**: "거절은 오류가 아니라 응답이다. 성공적인 HTTP 200 응답이므로 오류율만으로 만든 모니터링에는 나타나지 않는다. **거절을 별도 신호로 추적**하라."
- **세 가지 거절 방식(문서 표)**: ① 스트리밍 분류기 거절 → `stop_reason: refusal` ② API 입력·저작권 검증 → 400 오류 ③ 모델 자체 거절 → 일반 텍스트 응답.
- **대응**: 거절을 받으면 **컨텍스트를 초기화**(문제 턴 제거·재서술 또는 대화 비우기)해야 하며, 그냥 이어가면 계속 거절된다. 같은 모델에 다시 보내면 대개 또 거절되므로 **다른 모델로 재시도**(서버 측 폴백, SDK 미들웨어, 수동 재시도)를 권한다. 직접 재시도할 때는 폴백 크레딧 토큰을 넘겨 캐시 비용 이중 지불을 피한다. Haiku 5.5는 서버 폴백·폴백 크레딧이 없어 클라이언트에서 재시도를 구현해야 한다고 문서가 말한다.
- **배치**: Message Batch에서 거절된 요청은 **오류 결과가 아니라 성공 결과 + `stop_reason: refusal`**로 반환.
- **과금**: 거절 응답에도 사용량 지표가 제공되며, 과금 여부는 거절 시점과 범주에 따른다.
- **모니터링 제안**: `stop_reason` 분포(end_turn, max_tokens, refusal)를 대시보드에 올리고 거절률 급증을 경보로([거절률 모니터링](#refusal-rate-monitoring)).

## 그림으로 보기
```mermaid
flowchart TD
  R["요청"] --> A["API"]
  A -->|"HTTP 200, stop_reason=refusal"| M1["오류율 지표에 안 잡힘"]
  A -->|"400"| M2["오류율에 잡힘: 입력 검증 실패"]
```
```mermaid
flowchart LR
  F["refusal 감지"] --> Rs["컨텍스트 초기화"]
  F --> Fb["다른 모델로 폴백 재시도"]
  F --> Msg["사용자 안내 문구"]
```

## 예시
```python
if event.type == "message_delta" and event.delta.stop_reason == "refusal":
    log_refusal(event.delta.stop_details)   # category가 null일 수 있음
```
- 교육 활용: 오류 대시보드에 거절이 안 보이는 이유를 토의.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| refusal(stop_reason) | 정상 응답으로 오는 거절 신호 |
| HTTP 400 | 입력 검증 실패 오류 |
| 모델의 텍스트 거절 | 일반 답변처럼 보이는 거절 |
| [거절률 모니터링](#refusal-rate-monitoring) | 거절을 지표로 추적 |

## 더 읽을거리
- [Handle streaming refusals (Anthropic)](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals) — stop_reason·마이그레이션 노트.
