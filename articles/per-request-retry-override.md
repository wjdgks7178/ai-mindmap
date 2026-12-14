# 요청별 재시도 재정의

> LiteLLM 프록시에서는 **요청 헤더 `x-litellm-num-retries`**로 한 요청의 재시도 횟수를 정할 수 있고, **0으로 주면 그 요청만 재시도를 끈다.** 배포나 전역 설정보다 우선한다.

## 쉽게 말하면
회사 규정이 "연락 실패 시 3번 재시도"여도, 결제 확인처럼 두 번 하면 안 되는 일에는 "이번 건은 재시도 금지"라는 포스트잇을 붙이는 것과 같다. 포스트잇이 규정보다 우선한다.

## 자세히
(LiteLLM 라우팅 문서를 2026-12-14에 읽었다.)
- **우선순위(문서)**: `num_retries`를 정하는 출처가 4가지이며 높은 순으로 ① 요청 헤더 `x-litellm-num-retries`, ② 요청 본문, ③ 배포의 `litellm_params`, ④ `litellm_settings`다. 요청 단위 재정의가 가장 강하다.
- **0의 의미(문서)**: 요청에서 `0`으로 정하면 배포나 전역 설정과 상관없이 **재시도가 꺼진다.**
- **`max_retries`는 별개(문서)**: 라우터 호출에서는 제공사 클라이언트가 `max_retries: 0`으로 고정되므로 본문·`litellm_params`의 `max_retries`는 프록시 요청에 영향이 없다. 횟수는 `num_retries`로 조절한다([이중 재시도 증폭](#double-retry-amplification)).
- **쓰는 상황(제안)**
  1. **중복 실행이 위험한 호출**(결제, 메일 발송, 주문)은 헤더로 재시도를 0으로 하고 앱이 멱등 키로 직접 재시도 정책을 관리한다([멱등성](#idempotency-and-retries)).
  2. **사용자가 기다리는 실시간 호출**은 재시도를 줄여 지연을 낮춘다.
  3. **배치·백그라운드 작업**은 더 많은 재시도를 허용한다.
  4. 디버깅할 때 재시도를 꺼서 첫 실패 원인을 그대로 본다.
- **주의**: 헤더 이름과 동작은 LiteLLM 버전에 따라 다를 수 있으니 쓰는 버전 문서를 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
  H["요청 헤더 x-litellm-num-retries"] --> B["요청 본문"]
  B --> D["배포 litellm_params"]
  D --> G["litellm_settings"]
  H -. "가장 높은 우선순위" .-> R["최종 재시도 횟수"]
```
```mermaid
flowchart LR
  P["결제 호출"] --> Z["헤더 0 → 재시도 없음"]
  Q["배치 요약"] --> N["더 많은 재시도"]
```

## 예시
```bash
curl http://localhost:4000/chat/completions \
  -H "Authorization: Bearer $KEY" \
  -H "x-litellm-num-retries: 0" \
  -d '{"model":"gpt-x","messages":[{"role":"user","content":"hi"}]}'
```
- 교육 소재: "전체 규칙 + 예외 처리"의 우선순위 설계 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 요청 헤더 | 한 요청만 재정의 |
| 배포 설정 | 특정 모델 배포에 적용 |
| 전역 설정 | 모든 요청의 기본값 |
| [RetryPolicy](#retry-policy) | 오류 유형별 횟수 지정 |

## 더 읽을거리
- [Routing (LiteLLM)](https://docs.litellm.ai/docs/routing) — num_retries 우선순위와 0 설정(직접 읽음).
