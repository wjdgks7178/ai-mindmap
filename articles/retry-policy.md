# RetryPolicy

> LiteLLM의 **`RetryPolicy`는 오류 유형별로 재시도 횟수를 정한다**(`RateLimitErrorRetries`, `TimeoutErrorRetries`, `NotFoundErrorRetries` 등). 가장 구체적인 필드가 우선이고 미설정 항목은 `DefaultRetries`를 따른다.

## 쉽게 말하면
병원 응급·일반·단순 문의에 따라 재접수 횟수를 다르게 정해 두는 것이다.

## 자세히
(LiteLLM Router 문서 직접 확인.)
- `num_retries` 우선순위: 요청 헤더 `x-litellm-num-retries` > 요청 본문 > 배포 `litellm_params` > `litellm_settings`.
- `retry_after`: 재시도 전 최소 대기. `max_retries`는 **라우터 호출에 효과가 없고** `num_retries`를 써야 한다.
- `RetryPolicy`: 오류 유형별 횟수, **가장 구체적 필드가 이기고** 설정 안 한 필드는 `DefaultRetries`.
- 재시도와 [쿨다운](#cooldown-circuit-breaker)·폴백을 함께 설계한다: 실패 → 재시도 → 쿨다운 → 폴백.

## 그림으로 보기
```mermaid
flowchart LR
  E["오류 유형"] --> P{"RetryPolicy 필드"}
  P --> R1["RateLimitErrorRetries"]
  P --> R2["TimeoutErrorRetries"]
  P --> D["미설정 → DefaultRetries"]
```

## 예시
429는 재시도 많이, 404(모델 없음)는 재시도 0으로 설정.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| num_retries | 전체 재시도 수 |
| RetryPolicy | 오류 유형별 |

## 더 읽을거리
- [LiteLLM: Router (routing)](https://docs.litellm.ai/docs/routing) — 직접 읽음.
