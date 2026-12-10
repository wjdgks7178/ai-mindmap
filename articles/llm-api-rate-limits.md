# LLM API 속도 제한

> Claude API의 제한은 모델 계열별 **RPM·ITPM·OTPM**으로 측정되며, 초과하면 **429**와 `retry-after`가 온다. **캐시된 입력 토큰은 ITPM에 세지 않는다.**

## 쉽게 말하면
수도관 유량 제한과 같다. 짧은 순간에 한꺼번에 많이 쓰면 평균이 낮아도 막힌다. 저장해 둔 물(캐시)은 유량에 안 잡힌다.

## 자세히
(Claude 속도 제한 문서 2026-12-10 기준 직접 읽음. 수치는 자주 바뀌므로 문서 재확인.)
- 제한 종류: **지출 제한**(월 상한, Start $500·Build $1,000·Scale $200,000)과 **속도 제한**(RPM·ITPM·OTPM). 조직 수준에서 적용되고 워크스페이스별 하위 제한도 가능.
- 속도 제한은 **토큰 버킷** 알고리즘이라 고정 간격 리셋이 아니라 용량이 연속적으로 채워진다. 60 RPM이 초당 1건처럼 짧은 구간으로 시행될 수 있어 **짧은 폭주**도 429를 낸다.
- **캐시 인식 ITPM**: `input_tokens`(마지막 캐시 중단점 뒤)와 `cache_creation_input_tokens`는 세고 **`cache_read_input_tokens`는 세지 않는다**. 예: 2,000,000 ITPM + 캐시 적중 80% → 실질 1,000만 입력 토큰/분 처리 가능. OTPM은 실제 생성 토큰만 센다(`max_tokens`는 무관).
- **램프 제한**: 사용량이 급증하면 한도 이하여도 429. 오류 `details.error_code`가 `ramp_limit_exceeded`. 대응: `retry-after` 대기, 성공하는 수준을 유지하며 분당 한 단계씩만 증가.
- **월 지출 상한 도달**: HTTP 429 `rate_limit_error`이지만 `retry-after`가 없고 `error_code`가 `enforced_spend_limit_reached`. 재시도는 접근이 재개될 때까지 실패. 자체 설정 한도 도달은 HTTP 400.
- 응답 헤더: `retry-after`, `anthropic-ratelimit-requests-*`, `...input-tokens-*`, `...output-tokens-*`(limit·remaining·reset, RFC 3339).

## 그림으로 보기
```mermaid
flowchart TD
  R["요청"] --> C{"RPM·ITPM·OTPM 한도?"}
  C -->|초과| E["429 + retry-after"]
  C -->|램프 급증| X["429 ramp_limit_exceeded"]
  C -->|월 지출 상한| S["429 enforced_spend_limit_reached (retry-after 없음)"]
```

## 예시
응답의 `anthropic-ratelimit-*-remaining`을 읽어 요청 속도를 조절하고, 배치 작업은 처음에 낮게 시작해 점차 올린다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 속도 제한 | 짧은 구간 사용량 |
| 지출 제한 | 월 비용 상한 |

## 더 읽을거리
- [Claude Docs: Rate limits](https://platform.claude.com/docs/en/api/rate-limits) — 2026-12-10 기준 직접 읽음.
