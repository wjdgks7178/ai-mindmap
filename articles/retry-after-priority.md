# Retry-After 우선 규칙

> 서버가 응답 헤더 `Retry-After`로 **얼마 뒤 다시 시도하라고 알려 주면, 클라이언트 자체의 백오프 계산식보다 그 값을 먼저 따르는** 규칙. 서버가 가장 정확히 안다.

## 쉽게 말하면
식당 직원이 "20분 뒤에 오세요"라고 말하면 내가 계산한 "5분 뒤에 다시 와 볼까"보다 직원 말이 맞다. 대기 시간을 가장 잘 아는 쪽은 서버이므로 그 안내가 있으면 내 추측을 접는다.

## 자세히
(Claude API "Errors" 문서 기준)
- **SDK의 동작**: 기본적으로 실패한 요청을 **두 번까지 재시도**(총 3회 시도). `max_retries`(언어별 이름 다름)로 바꾸며 `0`이면 끈다.
- **재시도 여부**: 응답에 `x-should-retry` 헤더(`true`/`false`)가 있으면 **그것을 따른다.** 없으면 연결 오류, 타임아웃, 상태 코드 **408, 409, 429, 500 이상**을 재시도.
- **대기 시간**: 응답에 **`retry-after` 헤더가 있으면 그 시간만큼 기다린다.** 없으면 **0.5~8초의 지수 백오프**를 쓴다.
- **SDK 없이 쓸 때**: 직접 `x-should-retry`와 `retry-after`를 따르고 백오프와 재시도 한도를 둔다.
- **예외: 지출 한도 429**: 월 지출 상한에 닿아 생긴 429는 `retry-after`가 **없고** 접근이 재개될 때까지 계속 실패한다. 그래서 429 뒤 재시도는 **횟수를 제한**하라고 문서가 말한다(속도 제한 429와 원인이 둘이라 메시지로 구분할 수는 있지만 코드에서 메시지에 의존하지 말라는 권고).
- **529(overloaded_error)**: API가 일시적으로 과부하. 모든 사용자의 트래픽이 높을 때 발생 가능.
- **스트리밍 주의**: SSE 스트리밍 중에는 200 응답 뒤에도 오류가 발생할 수 있고, 이때는 표준 오류 처리가 아니라 스트림의 오류 이벤트로 처리한다.
- **구현 우선순위(제안)**: ① `x-should-retry: false`면 재시도하지 않는다 ② `Retry-After`가 있으면 그 값(필요하면 약간의 지터를 더해) 대기 ③ 없으면 [지터 있는 백오프](#full-jitter) ④ 총 재시도 횟수·시간 상한 ⑤ 같은 키로 중복 실행되지 않도록 멱등성 확보.

## 그림으로 보기
```mermaid
flowchart TB
    E["실패 응답"] --> S{"x-should-retry 있음?"}
    S -->|false| STOP["재시도 안 함"]
    S -->|true/없음| R{"Retry-After 있음?"}
    R -->|있음| W1["그 시간만큼 대기"]
    R -->|없음| W2["지터 백오프 0.5~8초"]
    W1 --> T["재시도(한도 내)"]
    W2 --> T
```

## 예시
```python
import anthropic
client = anthropic.Anthropic(max_retries=2)   # SDK가 retry-after를 자동으로 존중
# 직접 구현할 때
delay = float(resp.headers.get("retry-after", backoff(attempt)))
```
지출 한도 429는 기다려도 풀리지 않으므로 횟수를 제한하고 알림을 보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Retry-After | 서버가 주는 대기 시간(우선) |
| 지수 백오프+지터 | 힌트가 없을 때 클라이언트가 계산 |
| x-should-retry | 재시도 자체의 가부 |
| [몰림 현상](#thundering-herd) | 모두가 같은 Retry-After를 따르면 다시 몰릴 수 있어 소량의 지터 권장(일반 설명) |

## 더 읽을거리
- [Claude API errors](https://platform.claude.com/docs/en/api/errors) — SDK 재시도·헤더·429(열어서 읽음)
- [AWS: Exponential Backoff and Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — 힌트가 없을 때의 방식
