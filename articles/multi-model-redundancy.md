# 다중 모델 이중화

> 한 모델·한 제공자에만 의존하지 않도록 **폴백(대체 호출)과 교차 확인**을 설계하는 것. 제공자 장애·한도 초과·정책 거부·결함 상속에 대비한다.

## 쉽게 말하면
비행기 엔진이 두 개인 이유와 같다. 하나가 멈춰도 다른 하나로 계속 날 수 있다. AI 서비스도 한 모델이 막히면 다른 모델로 자동 전환하는 장치를 둔다.

## 자세히
(LiteLLM 공식 문서 Router·Reliability 기준 — 모델 이름은 문서 예시 자리표시자)
- **모델 그룹과 부하 분산**: 같은 `model_name`을 공유하는 배포(deployment)들이 한 그룹을 이루고 라우터가 이 사이로 요청을 분산한다. 기본 전략은 `simple-shuffle`(문서가 운영 권장), 그 외 `least-busy`, `latency-based-routing`, `cost-based-routing`. 사용량 기반 라우팅은 Redis 연산이 지연을 늘려 운영에는 권하지 않는다고 한다.
- **재시도**: `num_retries`로 실패한 호출을 재시도. 속도 제한 오류는 지수 백오프, 다른 오류는 즉시 재시도.
- **쿨다운**: `allowed_fails`와 `cooldown_time`으로 문제 배포를 일시 제외. 쿨다운은 배포 단위라 정상 배포는 계속 서비스한다(기본 5초).
- **폴백(다른 모델 그룹으로 전환)**: `num_retries` 후에도 실패하면 폴백 목록을 순서대로 시도한다. 오류 유형별로 `fallbacks`(그 외 오류, 예: RateLimitError), `context_window_fallbacks`(컨텍스트 초과), `content_policy_fallbacks`(콘텐츠 정책 위반). 예: `router_settings: fallbacks: [{"gpt-6-luna": ["gpt-6.1-sol"]}]`. 컨텍스트 사전 검사는 `enable_pre_call_checks: true`가 필요. 전역 `default_fallbacks`도 설정 가능.
- **교차 확인(일반 설계)**: 중요한 판단은 서로 다른 계열 모델 두 개에 시키고 불일치하면 사람에게. 결함 상속([상속](#defect-inheritance))을 줄이는 방법.
- **주의**: 폴백 모델은 품질·비용·프롬프트 민감도가 다르다. 평가셋으로 폴백 경로도 시험해야 한다. 데이터 처리 위치·계약이 다른 제공자로 보낼 때는 개인정보·규정 확인.

## 그림으로 보기
```mermaid
flowchart LR
    R["요청"] --> P["주 모델 그룹"]
    P -->|성공| OK["응답"]
    P -->|실패 후 재시도 소진| F1["폴백 1"]
    F1 -->|실패| F2["폴백 2"]
    F1 -->|성공| OK
    F2 --> OK
```

## 예시
```yaml
router_settings:
  num_retries: 2
  fallbacks: [{"main-model": ["backup-model"]}]
  context_window_fallbacks: [{"main-model": ["long-context-model"]}]
```
주 모델이 속도 제한이나 장애로 실패하면 보조 모델로 자동 전환되고, 긴 입력은 긴 컨텍스트 모델로 넘어간다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 폴백 | 실패 시 대체 모델로 전환 |
| 부하 분산 | 정상 시에도 요청을 나눔 |
| 교차 확인 | 두 모델 결과를 비교 |
| [모델 교체 추상화](#model-swap-abstraction) | 모델을 바꿔 끼우기 쉬운 인터페이스 |

## 더 읽을거리
- [LiteLLM Router](https://docs.litellm.ai/docs/routing) — 그룹·재시도·쿨다운·전략(열어서 읽음)
- [LiteLLM Fallbacks](https://docs.litellm.ai/docs/proxy/reliability) — 오류별 폴백 설정(열어서 읽음)
