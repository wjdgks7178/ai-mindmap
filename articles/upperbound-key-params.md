# 키 생성 상한 설정

> LiteLLM 관리자는 **`upperbound_key_generate_params`** 로 키 생성 요청의 상한을 두고, 초과 요청은 **HTTP 400으로 거부**된다(자동 축소가 아님). `default_key_generate_params`는 빠진 필드를 채운다.

## 쉽게 말하면
신입이 법인카드를 신청할 때 "월 한도는 최대 100만 원"이라는 규정을 두고, 초과 신청은 반려하는 것이다.

## 자세히
(LiteLLM 가상 키 문서 직접 확인.)
- 관리자는 `litellm_settings`의 `upperbound_key_generate_params`를 설정할 수 있다. 요청이 상한(예: `max_budget`)을 넘으면 **HTTP 400으로 거부**되고 값이 잘리지(clamped) 않는다.
- `default_key_generate_params`: 요청이 생략한 필드를 채운다.
- `key_alias_pattern`을 설정하면 별칭이 그 정규식과 맞아야 한다.
- 키 필드: `models`, `key_alias`, `max_budget`, `budget_duration`, `tpm_limit`, `rpm_limit`, `aliases`, `user_id`, `team_id`, `duration`.

## 그림으로 보기
```mermaid
flowchart TD
  R["키 생성 요청 max_budget=500"] --> U{"상한 ≤ upperbound?"}
  U -->|아니오| X["HTTP 400 거부"]
  U -->|예| K["키 발급"]
```

## 예시
상한 max_budget=100, 요청 500 → 거부, 요청 80 → 발급(수치 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 상한 | 초과 시 거부 |
| 기본값 | 생략 시 채움 |

## 더 읽을거리
- [LiteLLM: Virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys) — 직접 읽음.
