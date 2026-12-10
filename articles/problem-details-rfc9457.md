# Problem Details (RFC 9457)

> HTTP API 오류 응답을 **표준 JSON 형식(`application/problem+json`)** 으로 정하는 규격. `type`, `title`, `status`, `detail`, `instance` 다섯 표준 멤버가 있다.

## 쉽게 말하면
병원 진단서에 "병명, 요약, 심각도, 이번 환자 상세, 진단서 번호" 칸이 정해져 있어 어느 병원 문서든 읽을 수 있는 것과 같다.

## 자세히
(RFC 9457을 직접 읽었다.)
- 미디어 타입 `application/problem+json`(XML은 `application/problem+xml`). 모든 표준 멤버는 **선택**이다.
- **type**: 문제 유형을 식별하는 URI(생략하면 `about:blank` = HTTP 상태 외 의미 없음, 절대 URI 권장). **title**: 문제 유형의 짧은 요약(번역 외에는 동일해야 함). **status**: HTTP 상태 코드(참고용, 실제 응답과 같아야 함). **detail**: 이번 발생에 대한 설명으로 클라이언트가 해결하도록 돕는다(클라이언트는 이 문자열을 **파싱하지 말아야** 한다). **instance**: 이번 발생을 식별하는 URI.
- 타입이 틀린 멤버는 무시된다. 확장 멤버는 [오류 확장 멤버](#error-extension-members) 참고.
```json
{"type":"https://example.com/probs/out-of-credit","title":"You do not have enough credit.","status":403,"detail":"Balance is 30.","instance":"/account/12345/msgs/abc"}
```

## 그림으로 보기
```mermaid
flowchart LR
  E["오류 발생"] --> P["problem+json: type·title·status·detail·instance"]
  P --> C["클라이언트가 type으로 분기"]
```

## 예시
LLM 앱 API가 `type: .../rate-limited`로 분기 가능한 오류를 반환.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Problem Details | 표준화된 오류 본문 |
| 임의 JSON 오류 | 서비스마다 다름 |

## 더 읽을거리
- [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) — 직접 읽음.
