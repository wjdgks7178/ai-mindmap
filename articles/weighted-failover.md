# enable_weighted_failover

> **기본은 꺼져 있는** 옵션으로, **같은 모델 그룹 안에서만 재시도**한다(`simple-shuffle` 필요). `max_fallbacks`(기본 5)로 제한되고 컨텍스트·콘텐츠 정책 오류는 건너뛴다.

## 쉽게 말하면
같은 메뉴를 만드는 여러 주방 중 하나가 막히면 다른 주방으로 돌리되, 메뉴 자체가 안 되는 문제는 주방을 바꿔도 소용없어 제외한다.

## 자세히
(LiteLLM Router 문서 직접 확인.)
- `enable_weighted_failover`: **기본 off**. 같은 모델 그룹 내 재시도, `simple-shuffle`과만 동작, `max_fallbacks` 기본 **5**로 상한.
- **컨텍스트 창·콘텐츠 정책 오류는 건너뜀**(→ 별도 [컨텍스트 폴백](#context-window-fallback), 콘텐츠 정책 폴백).
- `order`로 우선순위 단계를 두면 단계가 실패할 때 다음 단계로 가고 단계마다 자체 재시도, 모두 소진되면 `fallbacks`를 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
  F["실패"] --> W{"weighted failover?"}
  W -->|예| G["같은 그룹 다른 배포 재시도 ≤ max_fallbacks"]
  W -->|아니오| N["order·fallbacks 경로"]
```

## 예시
같은 모델을 여러 계정/리전에 배포했을 때 장애 시 가중치대로 다른 배포로 전환.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 같은 그룹 내 | weighted failover |
| 다른 모델로 | fallbacks |

## 더 읽을거리
- [LiteLLM: Router (routing)](https://docs.litellm.ai/docs/routing) — 직접 읽음.
