# 생각 예산 설정

> 추론 모델이 답하기 전에 **얼마나 오래 생각할지 상한·수준을 정하는 설정**. 예전에는 토큰 수(`budget_tokens`)로, 최신 모델에서는 `effort` 수준으로 조절한다.

## 쉽게 말하면
시험 시간 배분이다. 쉬운 문제에 30분을 쓰면 낭비이고, 어려운 문제에 1분만 쓰면 틀린다. 생각 예산은 "이 문제에 최대 이만큼 고민해"라고 정해 주는 손잡이다.

## 자세히
(Claude 문서 Extended thinking, 2026-12-16 확인.)
- **수동 예산**: `thinking: {type: "enabled", budget_tokens: N}`. N은 최소 1,024, `max_tokens`보다 작아야 한다(생각 토큰도 max_tokens에 포함). 예산은 **목표이지 엄격한 상한이 아니며** 모델이 일찍 멈출 수도 있다. 하드 상한은 `max_tokens`.
- 시작점: 쉬운 일은 1,024 근처에서 늘려 가고, 어려운 일은 16,000 이상에서 조정. 32k 이상은 장시간 요청이 타임아웃에 걸릴 수 있어 배치 처리를 권한다.
- **예산을 바꾸면 프롬프트 캐시가 깨진다**(문서의 예: 4,000→8,000으로 바꾼 3번째 요청에서 cache read 0). 대화 중에는 값을 고정한다.
- **최신 방식**: Claude 4.7 이상은 `type: "enabled"`가 400 오류. `thinking: {type: "adaptive"}`로 바꾸고 `output_config: {effort: ...}`로 깊이를 조절한다. 문서 기준 Opus 5.5·Haiku 5.5의 기본 effort는 medium, 그 외 기본은 high. effort가 낮으면 쉬운 입력에서 아예 생각을 건너뛸 수 있다.
- 비용 확인은 응답의 `usage.output_tokens_details.thinking_tokens`.

## 그림으로 보기
```mermaid
flowchart TD
  A["작업 난이도"] --> B{"쉬움?"}
  B -->|"예"| C["낮은 effort<br/>또는 작은 예산"]
  B -->|"아니오"| D["높은 effort<br/>또는 큰 예산"]
  C --> E["빠르고 저렴"]
  D --> F["정확도 상승<br/>지연·비용 증가"]
```

## 예시
```json
{"model":"claude-sonnet-4-6","max_tokens":16000,
 "thinking":{"type":"adaptive"},"output_config":{"effort":"high"}}
```
- 분류·추출 같은 단순 작업은 effort를 낮춰 지연·비용을 줄이고, 코드 디버깅·수학은 높인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| budget_tokens | 생각 토큰 목표량(구 방식) |
| effort | 전반적 노력 수준(신 방식) |
| max_tokens | 생각+답변 전체의 하드 상한 |
| [숨겨진 사고 과정](#hidden-chain-of-thought) | 생각의 노출 방식; 예산은 생각의 양 |

## 더 읽을거리
- [Extended thinking (Claude 문서)](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) — 예산 규칙·적응형 사고 이전.
