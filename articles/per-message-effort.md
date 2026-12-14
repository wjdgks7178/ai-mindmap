# 메시지별 effort

> 대화 중간에 **메시지마다 effort 수준을 바꾸면서도 프롬프트 캐시를 유지**하게 해 주는 방법. 최상위 effort 값을 바꾸면 캐시가 깨질 수 있어서 생긴 기능이다.

## 쉽게 말하면
회의 중에 "이 안건은 빨리 넘어가고, 다음 안건은 꼼꼼히 하자"고 말만 바꾸는 것과 같다. 회의록(캐시된 앞부분)을 새로 쓰지 않고 진행 방식만 바꾼다.

## 자세히
Anthropic API 문서(effort, steering thinking)를 확인했다.
- 최상위 `output_config.effort`는 렌더링된 프롬프트에 반영되므로 요청 사이에 바꾸면 **캐시 접두부가 무효화**될 수 있다. 문서의 스크립트 예: 같은 설정의 두 번째 요청은 `cache_read_input_tokens=3546`로 캐시 히트, effort를 `medium→low`로 바꾼 세 번째 요청은 `cache_creation_input_tokens=3546`·읽기 0으로 **캐시 미스**.
- 해법: `messages` 안의 `system` 메시지로 effort를 지정하는 **per-message effort**(문서에서 베타로 표시)는 캐시를 유지한다. Fable 5.2·Mythos 5.2·Opus 5.5·Sonnet 5.5·Haiku 5.5 등 일부 모델·플랫폼에서 지원(플랫폼별 가용성은 문서 확인).
- 제약: Sonnet 5.5에서 `thinking: between_tools`, Haiku 5.5에서 `thinking: disabled`를 쓰면 메시지별 effort를 다른 레벨로 바꿀 때 **400 오류**. 턴마다 effort를 바꾸려면 적응형 생각을 써야 한다.
- 지원하지 않는 모델에선 대화 시작 때 수준을 정해 고정하거나, 캐시를 건드리지 않는 [프롬프트 문구 유도](#thinking-steering-prompt)를 쓴다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant App as 앱
  participant API as API
  App->>API: 요청1 (effort=medium, 캐시 생성)
  App->>API: 요청2 (같은 설정, 캐시 히트)
  App->>API: 요청3 (최상위 effort=low → 캐시 미스)
  App->>API: 요청3' (메시지별 effort=low → 캐시 유지)
```
```mermaid
flowchart TD
  C["긴 대화·캐시 사용"] --> Q{"턴마다 effort 변경?"}
  Q -->|"지원 모델"| P["메시지별 effort"]
  Q -->|"미지원"| F["수준 고정 또는 프롬프트 유도"]
```

## 예시
- 코딩 에이전트: 계획 단계는 high, 단순 확인 단계는 low로 그 턴만 낮춤.
- 비용 점검: 응답의 `cache_read_input_tokens`가 갑자기 0이 되면 최상위 effort가 바뀐 것은 아닌지 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 최상위 effort | 요청 전체에 적용, 바꾸면 캐시 영향 |
| 메시지별 effort | 특정 턴에만, 캐시 유지 |
| [effort 파라미터](#effort-parameter) | 상위 노드 |
| [프롬프트 캐싱](#prompt-caching) | 이 기능이 보호하려는 대상 |

## 더 읽을거리
- [Effort (Anthropic docs)](https://platform.claude.com/docs/en/build-with-claude/effort) — 캐시와 effort.
- [Steering thinking](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — 캐시 실험 스크립트.
