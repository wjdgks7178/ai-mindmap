# 컨텍스트 창 폴백

> 요청이 모델의 컨텍스트 길이를 넘을 때 **더 긴 컨텍스트를 가진 다른 모델로 전환**하는 폴백. LiteLLM에선 `context_window_fallbacks`로 설정한다.

## 쉽게 말하면
작은 가방에 짐이 안 들어가면 더 큰 가방으로 바꿔 담는 것이다.

## 자세히
(LiteLLM Router 문서 직접 확인.)
- `context_window_fallbacks`와 `content_policy_fallbacks`는 일반 `fallbacks`와 **별도 처리**를 받는다. 이 페이지는 구성 문법과 우선순위를 보여 주지 않고 신뢰성 문서로 연결한다.
- `enable_weighted_failover`는 같은 모델 그룹 내 재시도이며 컨텍스트·콘텐츠 정책 오류는 **건너뛴다**.
- 일반 원칙: 긴 컨텍스트 모델은 비용·지연이 커질 수 있으므로 폴백 후 비용을 모니터링하고, 가능하면 입력을 요약해 줄인다.

## 그림으로 보기
```mermaid
flowchart TD
  R["요청"] --> M["모델 A"]
  M -->|컨텍스트 초과| F["긴 컨텍스트 모델 B"]
```

## 예시
200K 토큰 문서가 들어오면 128K 모델 대신 긴 컨텍스트 모델로 우회.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 컨텍스트 폴백 | 길이 초과 전용 |
| 일반 폴백 | 장애·오류 전반 |

## 더 읽을거리
- [LiteLLM: Router (routing)](https://docs.litellm.ai/docs/routing) — 직접 읽음.
