# allowed_fails 카운트 모드

> LiteLLM 라우터에서 **`allowed_fails`를 설정하면(3 포함) 카운트 모드**로 바뀌어, `cooldown_time` 안에 그 값을 **초과**해 실패한 배포만 쿨다운된다.

## 쉽게 말하면
기본은 "한 번 크게 넘어지면 즉시 쉬게 함"이고, 카운트 모드는 "한 시간에 세 번 넘게 넘어져야 쉬게 함"이다.

## 자세히
(LiteLLM Router 문서 직접 확인.)
- `allowed_fails`를 **설정하지 않으면**: 429 한 번, 현재 분의 실패율 50% 초과, 401·404·408 중 하나면 쿨다운.
- **어떤 값이든 설정하면**(예: 3) 카운트 모드: `cooldown_time` 안에 `allowed_fails`를 **초과**해 실패해야 쿨다운.
- `cooldown_time` 기본 5초, 만료 시 자동 복귀. 배포별 설정은 `model_info`, `allowed_fails_policy`도 배포별 가능. `disable_cooldowns: True`로 끌 수 있다.

## 그림으로 보기
```mermaid
flowchart TD
  F["실패 발생"] --> M{"allowed_fails 설정됨?"}
  M -->|아니오| I["429·실패율>50%·401/404/408 → 즉시 쿨다운"]
  M -->|예| C["cooldown_time 내 실패 횟수 > N → 쿨다운"]
```

## 예시
일시적 오류가 잦은 공급자는 allowed_fails=3으로 느슨하게, 중요 배포는 즉시 쿨다운 기본값.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기본 | 즉시 쿨다운 조건 |
| 카운트 모드 | 횟수 초과 시 |

## 더 읽을거리
- [LiteLLM: Router (routing)](https://docs.litellm.ai/docs/routing) — 직접 읽음.
