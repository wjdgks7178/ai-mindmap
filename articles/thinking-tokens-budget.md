# 생각 토큰 예산

> 추론 모델이 답을 쓰기 전에 속으로 쓰는 **생각(reasoning/thinking) 토큰**은 출력 토큰 한도와 요금을 **함께** 쓴다. "얼마나 오래 생각하게 할지"를 정하는 것이 생각 토큰 예산이다.

## 쉽게 말하면
시험 시간이 정해져 있을 때 풀이(생각)에 시간을 다 쓰면 답안지를 쓸 시간이 없다. 생각 토큰은 풀이용 메모지이고, 그 메모지와 답안지는 같은 "출력 한도"라는 종이 한 묶음에서 나온다.

## 자세히
- **Anthropic (플랫폼 문서, 2026-10 기준)**
  - 수동 방식 `thinking: {type:"enabled", budget_tokens:N}`: 최소 **1,024**, `max_tokens`보다 작아야 한다(생각 토큰이 `max_tokens`에 포함). 예산은 상한이 아니라 **목표치**라 덜 쓸 수 있고, `max_tokens`가 실제 천장이다.
  - 시작점: 쉬운 작업은 1,024 근처에서 늘려 가고, 어려운 작업은 16,000 이상에서 조정. 32K 초과 예산은 배치 처리를 권장(긴 요청의 타임아웃 위험).
  - 실제 사용량은 `usage.output_tokens_details.thinking_tokens`로 확인한다.
  - **수동 방식은 레거시**: Opus 4.6·Sonnet 4.6에서 deprecated, 4.7 이후 모델(예: Opus 5.5, Sonnet 5.5, Haiku 5.5)은 `type:"enabled"`를 400 오류로 거부한다. 대신 `thinking:{type:"adaptive"}` + `output_config:{effort:...}`로 깊이를 조절한다. effort 기본값은 Opus 5.5·Haiku 5.5 `medium`, 그 외 지원 모델 `high`.
  - 예산을 바꾸면 프롬프트 캐시가 무효화된다(문서의 실험: 4,000→8,000으로 바꾼 세 번째 요청에서 캐시 재생성).
- **OpenAI (reasoning 가이드)**: 추론 토큰은 응답에 안 보이지만 컨텍스트를 차지하고 **출력 토큰으로 과금**된다(`output_tokens_details.reasoning_tokens`). `max_output_tokens`는 추론+가시 출력의 합 상한. 한도에 닿으면 `status: incomplete`, `incomplete_details.reason: max_output_tokens`이며 **보이는 글이 하나도 없는데 비용만 낼 수 있다**. 처음엔 **최소 25,000 토큰**을 남겨 두라고 권장. `reasoning.effort`는 모델별로 none~max 값이 있고 낮으면 빠르고 저렴, 높으면 어려운 문제용.
- **실무 규칙(해석)**: ① `max_tokens`는 "원하는 답 길이 + 생각 예산"으로 잡는다 ② 단순 분류·추출은 effort를 낮추거나 생각을 끈다 ③ 비용은 입력+출력(생각 포함)을 합산해 본다.

## 그림으로 보기
```mermaid
flowchart LR
    M["max_tokens 한도"] --> T["생각 토큰"]
    M --> A["가시 답변 토큰"]
    T --> B["둘 다 출력 요금"]
    A --> B
```
```mermaid
flowchart TD
    S["생각이 한도를 다 씀"] --> I["답변 시작 전 종료"]
    I --> R["빈 응답 + 비용 발생"]
    I --> F["대책: max_tokens 상향 또는 effort 하향"]
```

## 예시
- Python SDK(옛 방식): `thinking={"type":"enabled","budget_tokens":10000}, max_tokens=16000` — 생각 최대 약 1만, 답변에 6천 남김. 새 모델에서는 `thinking={"type":"adaptive"}`와 `effort`를 쓴다.
- 교육 포인트: "AI가 오래 생각할수록 비싸고 느리다, 그러나 어려운 문제에서만 이득"을 비용표로 보여 주기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [최대 출력 토큰](#output-token-limit) | 총 생성 상한. 생각 토큰 포함 |
| 생각 토큰 예산 | 그중 생각에 쓸 몫(목표치) |
| [적응형 사고](#adaptive-thinking) | 모델이 필요에 따라 생각량을 정함 |
| [테스트 타임 컴퓨트](#test-time-compute) | 추론 시 계산을 더 쓰는 개념 전반 |

## 더 읽을거리
- [Extended thinking (Anthropic 문서)](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) — 예산 규칙·마이그레이션(직접 읽음).
- [Reasoning guide (OpenAI)](https://developers.openai.com/api/docs/guides/reasoning) — 추론 토큰·incomplete·25,000 권장(직접 읽음).
