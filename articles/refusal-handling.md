# 거절 응답 처리

> 구조화 출력(Structured Outputs)을 쓸 때 **모델이 안전상 거절하면 스키마를 따르지 않을 수 있으므로**, 파싱 전에 `refusal` 필드를 확인해야 한다.

## 쉽게 말하면
주문서 양식에 맞춰 답하라고 했는데 직원이 "그건 답할 수 없습니다"라고 쪽지를 내밀면, 양식 칸에서 값을 찾으려 하기 전에 쪽지를 먼저 읽어야 한다.

## 자세히
(OpenAI 구조화 출력 가이드 앞부분을 직접 읽었다.)
- `text.format`을 `json_schema`, `strict: true`로 설정하면 **완료된 비거절 출력**이 스키마를 따른다.
- API가 `refusal` 필드를 추가해 안전 거절을 코드로 감지하게 한다. 거절 응답은 스키마를 따르지 않을 수 있다.
- 응답이 `max output tokens`에 걸려 **잘린(incomplete)** 경우도 있으므로 상태를 확인한다.
- 순서: ① 오류·상태 확인 ② `refusal` 확인 ③ 파싱 ④ 스키마가 표현 못 하는 업무 규칙 검증.
```python
if resp.refusal: handle_refusal()
else: data = json.loads(resp.output_text)
```
(의사 코드 — 실제 필드 접근 경로는 SDK 버전별 문서 확인.)

## 그림으로 보기
```mermaid
flowchart TD
  R["응답"] --> S{"완료됐나?"}
  S -->|아니오| I["incomplete 처리"]
  S -->|예| F{"refusal 있나?"}
  F -->|예| H["거절 안내·로그"]
  F -->|아니오| P["파싱·검증"]
```

## 예시
고객 응답 JSON 자동 처리 파이프라인에서 refusal이 오면 사람 검토 큐로 보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JSON 모드 | 유효한 JSON만 보장 |
| Structured Outputs | 스키마 준수 보장(비거절 시) |

## 더 읽을거리
- [OpenAI: Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) — 2026-12-10 기준 앞부분 직접 읽음(뒤 약 55,000자는 읽지 못함).
