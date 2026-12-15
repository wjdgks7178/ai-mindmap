# 생각 표시 모드

> `display`는 thinking 설정의 필드로, 응답에 **thinking 블록의 내용을 어떻게 돌려줄지**를 정한다. `"summarized"`는 요약문, `"omitted"`는 빈 문자열(서명만), `"updates"`(베타)는 도구 사이의 진행 업데이트만 보여 준다. 청구 금액은 모드와 무관하다.

## 쉽게 말하면
회의 녹음에서 "전체 속기록(안 줌)", "요약본(summarized)", "참석했다는 서명만(omitted)" 중 무엇을 받을지 정하는 옵션이다. 속기를 받든 안 받든 회의 시간(청구)은 같다. 요약을 받지 않으면 결과 보고서가 먼저 나온다.

## 자세히
Anthropic Thinking 문서를 직접 열어 확인했다(2026-12-15).
- **값**:
  - `"summarized"`: thinking 블록에 추론의 **요약**이 들어간다. Opus 4.6·Sonnet 4.6 이전 모델의 기본값.
  - `"omitted"`: 블록은 오지만 `thinking` 필드가 비어 있고 `signature`에 암호화된 전체 추론이 실려 다회전 연속성을 유지한다. Fable 5.x·Mythos 5.x·Opus 5.5·Opus 5·Sonnet 5.5·Sonnet 5·Opus 4.8·4.7·Haiku 5.5 등의 기본값.
  - `"updates"`(베타): `omitted`와 같되 도구 호출 사이에 쓰는 **짧은 진행 업데이트**가 읽을 수 있는 텍스트로 온다. 베타 헤더 `thinking-display-updates-2026-08-18` 필요.
- **어떤 raw도 안 준다**: "어떤 display 설정도 원시 사고 사슬을 돌려주지 않는다." 요약은 대상 모델과 다른 모델이 만들고, 사고 모델은 요약 출력을 받지 않는다.
- **효과 — 지연**: 사용자에게 thinking을 보여 주지 않는다면 `"omitted"`로 두는 것이 이점이다. 스트리밍 때 서버가 thinking 토큰 스트리밍을 건너뛰고 서명만 보내서 **첫 텍스트 토큰이 더 빨리** 나온다.
- **효과 — 비용**: 청구는 같다. "생략해도 전체 thinking 토큰이 청구된다. 줄어드는 것은 지연이지 비용이 아니다." 청구되는 출력 토큰과 눈에 보이는 토큰은 다르다. 내부 추론 토큰 수는 `usage.output_tokens_details.thinking_tokens`로 본다.
- **주의**: thinking 블록을 다음 요청에 보낼 때는 그대로(수정 없이) 돌려보낸다. `omitted` 블록의 `thinking` 필드에 넣은 텍스트는 무시된다. 대화 중 `display` 값을 바꾸는 것은 지원된다. `display`는 `disabled`·`between_tools`와 함께 쓸 수 없다. 모델이 단순 요청에서 생각을 건너뛰면 `display`와 무관하게 thinking 블록이 없다.
- **요약을 보는 올바른 방법**: 응답 본문에 추론을 써 달라고 요청하는 대신 `summarized`를 쓴다. 일부 모델은 본문에 내부 추론을 요구하면 `stop_details.category: "reasoning_extraction"`으로 거부할 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  T["모델 thinking 생성"] --> D{"display"}
  D -->|"summarized"| S["요약 텍스트 + signature"]
  D -->|"omitted"| O["빈 thinking + signature"]
  D -->|"updates"| U["진행 업데이트 텍스트만"]
  S --> B["청구: 동일"]
  O --> B
  U --> B
```
```mermaid
flowchart TD
  O["omitted"] --> F["thinking 토큰 스트리밍 생략"]
  F --> L["첫 텍스트 토큰 빨라짐"]
```

## 예시
```python
thinking={"type": "adaptive", "display": "summarized"}   # 요약 보기
thinking={"type": "adaptive", "display": "omitted"}      # 사용자에게 안 보여 줄 때 지연 단축
```
- 고객용 챗봇은 추론 내용을 숨기므로 `omitted`로 두고, 디버깅 환경에서만 `summarized`로 바꿔 요약을 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| summarized | 요약문 반환 |
| omitted | 빈 필드·서명만, 지연 단축 |
| updates | 도구 사이 진행 업데이트만 텍스트로 |
| [thinking 끄기](#thinking-disable-rules-by-model) | 생각 자체를 줄이거나 끔(청구도 줄어듦) |

## 더 읽을거리
- [Thinking — Controlling thinking display](https://platform.claude.com/docs/en/build-with-claude/thinking) — 값과 기본값.
- [Steering thinking — Pricing](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — thinking_tokens와 청구.
