# API 에러 응답 설계

> API가 실패했을 때 **사람과 기계가 모두 이해할 수 있는 일관된 형식**으로 오류를 돌려주는 설계다. 표준으로는 **RFC 9457 "Problem Details"**(`application/problem+json`)가 있다. AI 에이전트가 오류를 읽고 스스로 고치게 하려면 특히 중요하다.

## 쉽게 말하면
병원 **진단서 양식**이다. 환자마다 의사가 자기 방식대로 휘갈겨 쓰면 다른 병원이 읽지 못한다. "병명(type), 제목(title), 심각도(status), 이번 환자 설명(detail)" 칸이 정해진 양식이면 누구나 읽고 후속 조치를 한다.

## 자세히
(출처: RFC 9457을 열어 확인, 2026-12-03. 이 RFC는 RFC 7807을 대체한다. 에이전트 맥락은 일반론.)
- **목적**: HTTP API 응답에서 **표준화된 기계 판독 오류 형식**을 제공해 API마다 사용자 정의 오류 형식을 만들거나 HTTP 상태 코드의 의미를 다시 정의할 필요가 없게 한다. 일반적인 문제 유형 URI를 위한 IANA 레지스트리도 만든다.
- **미디어 타입**: JSON은 `application/problem+json`, XML은 `application/problem+xml`.
- **표준 멤버**
  | 멤버 | 의미 |
  |---|---|
  | `type` | 문제 **유형을 식별하는 URI**. 생략하면 `about:blank` — "HTTP 상태 코드 이상의 추가 의미가 없다"는 뜻 |
  | `title` | 문제 유형의 짧고 **사람이 읽는** 요약 |
  | `status` | HTTP 상태 코드(참고용·advisory) |
  | `detail` | **이번 발생**에 특정한 사람이 읽는 설명 |
  | `instance` | 이번 발생을 식별하는 URI |
- **확장 멤버**: 문제 유형별로 자기 필드를 추가할 수 있다(예: 잔액). 클라이언트는 **모르는 확장은 무시**해야 한다.
- **예(문서 요지)**: 403 응답에 `type`, `title`, `detail`, `instance`와 잔액 부족을 나타내는 확장 필드.
- **설계 요령(일반론)**: 상태 코드는 맞게 쓰고 본문에 **원인과 고치는 방법**, 필드별 검증 오류 목록, 재시도 가능 여부, 추적용 ID를 담는다. 민감한 내부 정보(스택 트레이스, SQL)는 노출하지 않는다.
- **에이전트 맥락**: 도구의 오류 메시지는 **구체적이고 다음 행동을 알려 줄수록** 에이전트가 스스로 수정한다 → [도구 설명 작성법](#tool-description-design)의 "오류 메시지" 원칙. 속도 제한은 `Retry-After`와 함께 → [속도 제한과 429](#rate-limiting-429).

## 그림으로 보기
```mermaid
flowchart LR
  E["오류 발생"] --> R["Content-Type: application/problem+json"]
  R --> F["type · title · status · detail · instance + 확장"]
  F --> C["클라이언트: 파싱해 처리"]
```
```mermaid
flowchart TD
  X["오류 응답"] --> X1["기계: type·status로 분기"]
  X --> X2["사람: title·detail로 이해"]
  X --> X3["에이전트: 고치는 방법으로 재시도"]
```

## 예시
```http
HTTP/1.1 403 Forbidden
Content-Type: application/problem+json

{"type":"https://example.com/probs/out-of-credit",
 "title":"You do not have enough credit.",
 "status":403,
 "detail":"Your current balance is 30, but that costs 50.",
 "instance":"/account/12345/msgs/abc",
 "balance":30}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Problem Details | 표준화된 오류 본문 형식 |
| HTTP 상태 코드 | 오류 범주(본문 형식과 별개) |
| 자체 정의 오류 JSON | 서비스마다 달라 클라이언트가 따로 대응 |
| [속도 제한과 429](#rate-limiting-429) | 특정 오류와 헤더 |
| [HTTP 상태 코드](#http-status-codes) | 상위 개념 |

## 더 읽을거리
- [RFC 9457 — Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) — 표준 멤버, 미디어 타입, 확장(열어서 확인).
