# num_retries 우선순위

> LiteLLM에서 **`num_retries`는 네 곳에서 정할 수 있고, 요청 헤더 > 요청 본문 > 배포(`litellm_params`) > 전역(`litellm_settings`) 순으로 이긴다.** 호출자는 언제나 요청 한 건의 재시도를 바꾸거나 0으로 끌 수 있다.

## 쉽게 말하면
회사 지침(전역)에 "결재 반려 시 3번까지 재상정"이라고 적혀 있고, 부서 규정(배포)은 "5번", 담당자가 서류에 직접 "이 건은 0번"이라고 써 붙였다면 서류 위 메모가 이긴다. 가장 구체적이고 가장 가까운 지시가 먼저다.

## 자세히
(LiteLLM Router 문서 직접 확인, 2026-12-10.)
- 순위(높은 것부터): ① `x-litellm-num-retries` 헤더(프록시 전용) ② 요청 본문의 `num_retries` ③ `model_list`의 배포별 `litellm_params.num_retries` ④ `litellm_settings`의 전역 기본값.
- 배포 값은 요청에 값이 없을 때 적용되고, 전역 기본값을 덮어쓴다.
- **`max_retries`와 다르다.** `num_retries`는 LiteLLM 자체 재시도 루프이고, `max_retries`는 공급자 SDK 내부 재시도다. 라우터를 거치는 호출에서는 LiteLLM이 공급자 클라이언트를 `max_retries: 0`으로 고정하므로 본문·`litellm_params`의 `max_retries`는 효과가 없다.
- 이유: 두 겹이 동시에 재시도하면 배포에 `num_retries: N`일 때 한 요청이 (1+N)² 번의 상류 호출로 불어난다. 이를 막으려는 의도적 설계다.
- 오류 유형별로 횟수를 나누려면 [재시도 정책](#retry-policy)(`RetryPolicy`)을 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
  A["요청 도착"] --> B{"헤더에 값?"}
  B -- "있음" --> Z["그 값 사용"]
  B -- "없음" --> C{"본문에 값?"}
  C -- "있음" --> Z
  C -- "없음" --> D{"배포 litellm_params에 값?"}
  D -- "있음" --> Z
  D -- "없음" --> E["litellm_settings 전역 기본값"]
  E --> Z
```
```mermaid
flowchart LR
  R["요청 1건"] --> L["LiteLLM 재시도 루프<br/>num_retries"]
  L --> S["공급자 SDK<br/>max_retries 0 고정"]
  S --> U["상류 API"]
```

## 예시
```python
router = Router(model_list=model_list, num_retries=3, retry_after=5)
# 이 요청만 재시도 없이 즉시 실패 처리 (프록시 헤더)
# curl ... -H "x-litellm-num-retries: 0"
```
결제처럼 중복 실행이 위험한 호출은 헤더로 0을 지정하고, 나머지는 전역 3으로 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| num_retries | LiteLLM 재시도 루프 횟수, 4단계 우선순위 |
| max_retries | 공급자 SDK 내부 재시도, 라우터 경유 시 0으로 고정 |
| [RetryPolicy](#retry-policy) | 오류 유형별 횟수, 가장 구체적 필드 우선 |
| retry_after | 재시도 전 최소 대기 시간(초) |

## 더 읽을거리
- [LiteLLM: Router 라우팅·재시도](https://docs.litellm.ai/docs/routing) — "Where num_retries can be set, and which one wins" 절을 직접 읽음.
