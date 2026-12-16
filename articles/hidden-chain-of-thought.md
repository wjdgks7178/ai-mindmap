# 숨겨진 사고 과정

> 추론 모델이 답하기 전에 만드는 **긴 내부 사고(chain of thought)** 를 사용자에게 원문 그대로 보여 주지 않고 **요약본만** 보여 주거나 숨기는 설계.

## 쉽게 말하면
시험에서 풀이용 연습장은 학생 것이고 채점관에게는 정리한 답안만 낸다. 연습장에는 막힌 시도와 엉뚱한 가정이 섞여 있다. 숨겨진 사고 과정은 이 연습장에 해당한다. 요금은 연습장에 쓴 분량만큼 나가는데 연습장 자체는 못 보는 점이 논란이다.

## 자세히
- **OpenAI o1(2024)**: 원문 CoT를 숨기는 이유로 ① 모델이 자유롭게 생각해야 감시(조작 시도 탐지 등)가 의미 있고, 그래서 CoT에 정책 준수·사용자 선호를 학습시키지 않겠다는 것, ② 정렬되지 않은 사고가 노출되는 것 방지, ③ 사용자 경험·경쟁 우위를 든다. 대신 사용자에게는 **CoT 요약**을 보여 주고, 모델은 유용한 생각을 최종 답에 다시 적도록 훈련한다(OpenAI 글, 2026-12-16 확인).
- **Anthropic**: 문서(2026-12-16 확인)에 따르면 응답에 `thinking` 블록이 **요약된 사고**로 오고, 표시 방식은 `display` 파라미터로 조절하며, 문서(2026-12-16)상 Claude 5 계열·Opus 4.7/4.8 등에서는 기본값이 `"omitted"`(thinking 필드가 비어 있고 암호화된 `signature`만 옴), Opus·Sonnet 4.6 이하는 기본 `"summarized"`다. 사고 토큰은 출력 토큰으로 과금되며 `usage.output_tokens_details.thinking_tokens`로 확인한다. 사고 블록은 암호화되어 다음 턴에 되돌려 보낼 수 있다. 수동 예산(`budget_tokens`, 최소 1,024)은 레거시로, Claude 4.7 이상은 400 오류이고 `thinking: {type: "adaptive"}` + `effort`를 쓴다.
- **트레이드오프**: 투명성·디버깅은 줄지만, 감시 가능성과 안전성은 늘 수 있다는 것이 업체 주장이다. 요약이 실제 사고와 얼마나 일치하는지(충실성)는 별도의 연구 주제다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["질문"] --> T["내부 사고<br/>원문 CoT"]
  T --> S["요약본"]
  T --> A["최종 답"]
  S --> U["사용자 화면"]
  A --> U
  T -. 과금 .-> B["사고 토큰 비용"]
```
```mermaid
sequenceDiagram
  participant 앱
  participant API
  앱->>API: 요청 thinking adaptive
  API-->>앱: thinking 블록 요약 + text 블록
  앱->>API: 다음 턴에 thinking 블록 그대로 반환
```

## 예시
- 도구 호출이 끼는 에이전트에서는 이전 턴의 thinking 블록을 수정 없이 되돌려 보내야 이어서 추론한다.
- 비용 점검: 응답의 `thinking_tokens`가 출력 토큰의 대부분이면 effort를 낮춘다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 숨겨진 CoT | 사용자에게 안 보이는 원문 사고 |
| CoT 요약 | 사용자에게 보이는 정리본 |
| "단계별로 생각해" 프롬프트 | 답안에 풀이를 쓰게 하는 기법(보이는 CoT) |
| 사고 예산·effort | 얼마나 오래 생각하게 할지 조절 |

## 더 읽을거리
- [Learning to reason with LLMs (OpenAI)](https://openai.com/index/learning-to-reason-with-llms/) — o1의 CoT 숨김 이유.
- [Extended thinking (Claude 문서)](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) — 사고 블록·예산·적응형 사고 이전 방법.
