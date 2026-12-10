# 키별 예산과 속도 제한

> LiteLLM 프록시는 **가상 키마다 지출 상한과 분·요청 제한**을 걸 수 있다(`max_budget`, `budget_duration`, `tpm_limit`, `rpm_limit`).

## 쉽게 말하면
회사 법인카드를 직원마다 월 한도와 분당 사용 횟수를 정해 나눠 주는 것과 같다. 누가 폭주해도 전체가 멈추지 않는다.

## 자세히
(LiteLLM 가상 키 문서를 직접 읽었다.)
```bash
curl http://0.0.0.0:4000/key/generate -H "Authorization: Bearer <master-key>" -H "Content-Type: application/json" -d '{"models":["gpt-6-luna"],"key_alias":"team-search","max_budget":100,"budget_duration":"30d","tpm_limit":1000,"rpm_limit":100}'
```
- `max_budget`: 키의 지출 상한(USD). `budget_duration`: 예산 초기화 주기(예 `"10d"`).
- `tpm_limit`·`rpm_limit`: 분당 토큰·요청 제한.
- `duration`: 키 만료(예 `"30d"`). `models`: 호출 가능한 모델.
- 관리자는 `upperbound_key_generate_params`로 상한을 둘 수 있고, 초과하면 **HTTP 400으로 거부**된다(자동 축소 아님). `default_key_generate_params`는 빠진 필드를 채운다.
- 예시 모델명(`gpt-6-luna` 등)은 문서의 샘플이다.

## 그림으로 보기
```mermaid
flowchart TD
  K["가상 키"] --> B{"예산 초과?"}
  K --> R{"rpm/tpm 초과?"}
  B -->|예| X["거부"]
  R -->|예| X
```

## 예시
실험 팀 키는 월 $100, 분당 100요청으로 제한하고 운영 키는 별도 한도로 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 예산 | 누적 비용 상한 |
| 속도 제한 | 단위 시간당 사용량 상한 |

## 더 읽을거리
- [LiteLLM: Virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys) — 직접 읽음.
