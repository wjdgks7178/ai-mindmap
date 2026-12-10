# 쿨다운과 서킷 브레이커

> LiteLLM 라우터는 **문제가 있는 배포를 잠시 로테이션에서 빼는 쿨다운**을 가진다. 서킷 브레이커와 비슷한 역할이지만 문서에 그 용어는 없다.

## 쉽게 말하면
고장 난 매장 계산대를 잠깐 닫고 다른 계산대로 안내했다가, 몇 초 뒤 다시 열어 보는 것과 같다.

## 자세히
(LiteLLM Router 문서 직접 확인.)
- `cooldown_time` 기본 **5초**. 만료되면 자동 복귀.
- `allowed_fails` 미설정 시: **429**, 현재 분의 **실패율 50% 초과**, 또는 **401·404·408**이면 즉시 쿨다운.
- `allowed_fails`를 설정하면(3 포함) 카운트 모드: `cooldown_time` 안에 그 값을 **초과**해 실패해야 쿨다운.
- 배포별 설정은 `model_info`, 전체 끄기는 `disable_cooldowns: True`.
- 재시도: `num_retries`(헤더 `x-litellm-num-retries` > 요청 본문 > `litellm_params` > `litellm_settings`), `retry_after`, `RetryPolicy`(오류 유형별 횟수). `max_retries`는 라우터 호출에 효과 없음.
- `enable_weighted_failover`는 기본 꺼짐, `max_fallbacks` 기본 5.

## 그림으로 보기
```mermaid
stateDiagram-v2
  [*] --> 정상
  정상 --> 쿨다운: 429 · 실패율 50% 초과 · 401/404/408
  쿨다운 --> 정상: cooldown_time 5초 경과
```

## 예시
allowed_fails=3, cooldown_time=30으로 두면 30초 안에 4번 실패한 배포만 빠진다(설정 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 쿨다운 | 일시 제외 후 자동 복귀 |
| 재시도 | 같은 요청 다시 시도 |
| 폴백 | 다른 모델로 전환 |

## 더 읽을거리
- [LiteLLM: Router (routing)](https://docs.litellm.ai/docs/routing) — 직접 읽음.
