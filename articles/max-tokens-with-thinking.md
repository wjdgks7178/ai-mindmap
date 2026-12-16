# 생각 포함 max_tokens 설정

> 사고를 켠 요청에서는 `max_tokens`가 **사고 + 답변 합계**의 상한이다. 답변이 잘리지 않도록 생각할 몫까지 넉넉히 잡아야 한다.

## 쉽게 말하면
시험지 한 장에 풀이와 정답을 모두 써야 한다면, 풀이가 길어질 때를 대비해 종이를 넉넉히 줘야 한다. 풀이로 종이를 다 쓰면 정답 칸이 없어진다.

## 자세히
(Claude 문서 "Steering thinking", "Extended thinking", 2026-12-16 확인.)
- `max_tokens`는 생각과 응답 텍스트를 합친 **하드 상한**이다. 사고 없는 응답 기준으로 잡은 값은 어려운 요청에서 너무 작을 수 있다.
- `effort`가 `high` 이상이면 모델이 오래 생각해 한도를 소진하기 쉽다. `stop_reason: "max_tokens"`가 보이면 두 가지 처방: ① `max_tokens`를 올려 사고+답변 여유를 준다, ② effort를 낮춰 답변 몫을 남긴다. 사고가 필요한 요청이면 ①, 과하게 생각한 요청이면 ②.
- 도구 사용 루프에서는 **요청마다** 별도의 `max_tokens`라서 한 턴 전체의 비용 상한이 되지 않는다.
- 수동 예산 방식(구형)에서는 `budget_tokens`가 `max_tokens`보다 작아야 하고 최소 1,024였다. 최신 모델은 적응형 사고 + effort 사용.
- 32k를 넘는 긴 사고는 장시간 요청 문제로 배치 처리를 권한다(Extended thinking 문서).

## 그림으로 보기
```mermaid
flowchart LR
  M["max_tokens 16000"] --> T["사고 토큰"]
  M --> A["답변 토큰"]
  T -->|"사고가 너무 길면"| X["답변 공간 부족<br/>stop_reason max_tokens"]
```

## 예시
- 분류 작업: `max_tokens=1000`, effort low.
- 복잡한 코드 리뷰: `max_tokens=16000`, effort high.

## 헷갈리는 것과 비교
| 설정 | 역할 |
|---|---|
| max_tokens | 합계 하드 상한 |
| effort | 사고량 선호 |
| budget_tokens(구형) | 사고 목표 토큰 |

## 더 읽을거리
- [Steering thinking](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — 비용 통제와 max_tokens.
