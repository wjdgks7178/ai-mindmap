# between_tools 모드

> Sonnet 5.5에서 `thinking: {"type": "between_tools"}`로 설정하면 **응답 시작 전 생각 없이** 바로 답하거나 도구를 부르고, 도구 사이에서만 생각하게 하는 모드.

## 쉽게 말하면
회의 전에 길게 고민하지 않고 일단 행동하되, 중간 결과가 나올 때마다 그때그때 생각하는 즉흥형 진행이다. 지연을 줄이고 싶을 때 쓴다.

## 자세히
Anthropic effort 문서의 Sonnet 5.5 항목을 확인했다.
- 선행 생각 없이 응답하게 하려면 `thinking: {"type": "disabled"}`가 **아니라** `between_tools`를 보낸다.
- 지원 범위: `low`, `medium`, `high` effort에서 동작. **`xhigh`·`max`에서는 400 오류** → 그 수준에선 기본인 적응형 생각을 쓴다.
- 제약: `between_tools`와 함께 메시지별 `output_config.effort`를 다른 레벨로 바꾸면 400 오류. 턴마다 effort를 바꾸려면 적응형 생각을 사용.
- 비교: Haiku 5.5는 `high` 이하에서 `thinking: {"type": "disabled"}`로 생각을 끌 수 있으나 `xhigh`·`max`에선 400. Opus 5.5는 생각을 끌 수 없고(`disabled`는 모든 레벨에서 400) effort가 주 조절 수단이다.
- 모델마다 규칙이 달라서, 새 모델을 쓸 때는 해당 모델 문서의 "생각 끄기" 항목을 먼저 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["적응형: 선행 생각 + 도구 사이 생각"]
  B["between_tools: 선행 생각 없음, 도구 사이만"]
```
```mermaid
flowchart TD
  Q["Sonnet 5.5에서 선행 생각을 줄이려면"] --> L{"effort가 xhigh·max?"}
  L -->|"예"| AD["적응형 사용, effort를 낮추기"]
  L -->|"아니오"| BT["between_tools 사용 가능"]
```

## 예시
- 실시간 챗봇: effort medium + `between_tools`로 첫 토큰 지연을 줄인다.
- 장기 에이전트 코딩: 적응형 생각을 유지하고 effort로 조절한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| between_tools | 선행 생각 생략, 도구 사이 생각 |
| disabled | 생각 자체를 끔(모델·레벨별 지원 다름) |
| [인터리브 생각](#interleaved-thinking) | 도구 사이 생각이라는 일반 개념 |
| [적응형 생각](#adaptive-thinking) | 모델이 매번 결정하는 기본 방식 |

## 더 읽을거리
- [Effort (Anthropic docs)](https://platform.claude.com/docs/en/build-with-claude/effort) — 모델별 생각 끄기 규칙.
