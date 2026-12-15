# 모델별 생각 끄기 규칙

> Claude의 thinking을 끄는 방법은 모델마다 다르다. 어떤 모델은 `thinking: {"type": "disabled"}`를 허용하고, 어떤 모델은 400 오류를 내며, Sonnet 5.5는 대신 **`between_tools`**를 쓴다. 보내기 전에 모델별 표나 Models API로 확인해야 한다.

## 쉽게 말하면
엘리베이터마다 "문 닫힘" 버튼이 있는 층이 다르다. 어떤 건물은 모든 층에서 되고, 어떤 건물은 낮은 층에서만 되고, 어떤 건물은 아예 안 된다. 같은 버튼을 눌렀다고 같은 결과가 나오지 않으니 건물별 안내판을 먼저 본다.

## 자세히
Anthropic Thinking 문서의 모델별 구성표(2026-12-15 열람)에서 확인했다.
- **`disabled` 허용**: 
  - Opus 5, Haiku 5.5: **`high` 이하 effort에서만** thinking off (`xhigh`·`max`에서는 400 오류).
  - Sonnet 5, Opus 4.8·4.7·4.6, Sonnet 4.6, Opus/Sonnet 4.5, Haiku 4.5: thinking off 허용.
- **`disabled` 거부(400)**: Opus 5.5, Sonnet 5.5, Fable 5.2·5.1·5, Mythos 5.2·5.1·5, Mythos Preview. 이 모델들은 thinking을 끌 수 없다.
- **Sonnet 5.5의 `between_tools`**: `disabled` 대신 `thinking: {"type": "between_tools"}`를 보내면 **선행(up-front) thinking이 꺼지고**, 도구 호출 사이의 진행 업데이트(progress updates)는 계속 돌아온다. `high` 이하 effort에서만 허용, `xhigh`·`max`는 400 오류. 이 값은 다른 필드를 받지 않으며 `display`와도 함께 못 쓴다. 도구가 없으면 응답은 텍스트뿐이다.
- **수동 예산**: `"enabled"` + `budget_tokens`는 5세대 모델 대부분에서 400 오류이고, 구형(Opus 4.5 등)과 일부 모델에서만 확장 thinking으로 동작한다.
- **조합 제약**: Haiku 5.5는 thinking을 끈 상태에서 요청별 `output_config.effort`를 현재 레벨과 다르게 보내면 400 오류. Sonnet 5.5의 `between_tools`에서도 메시지별 effort를 다른 레벨로 바꾸면 400. 턴마다 effort를 바꾸려면 적응형 thinking을 쓴다.
- **부작용**: Opus 5에서 thinking을 끄면 가끔 도구 호출이 일반 텍스트로 나오거나 내부 XML 태그가 출력에 보일 수 있다(문서 경고). Haiku 5.5는 thinking이 꺼진 채 JSON 출력을 요청하면 필요한 도구 호출을 건너뛸 수 있다.
- **확인 방법**: Models API의 `capabilities.thinking.types.disabled.supported`, `...between_tools.supported`를 읽는다.
- **먼저 할 것**: 생각을 줄이려면 thinking을 끄기 전에 **effort를 낮춘다**.

## 그림으로 보기
```mermaid
flowchart TD
  Q["thinking 끄고 싶다"] --> M{"모델"}
  M -->|"Opus 5.5·Fable·Mythos"| N["끌 수 없음 · effort 낮추기"]
  M -->|"Sonnet 5.5"| B["between_tools · high 이하"]
  M -->|"Opus 5·Haiku 5.5"| D["disabled · high 이하"]
  M -->|"Sonnet 5·4.x"| D2["disabled 허용"]
```
```mermaid
flowchart LR
  E["effort xhigh·max"] --> X["disabled / between_tools → 400"]
  E2["effort high 이하"] --> OK["허용(모델에 따라)"]
```

## 예시
```python
# Sonnet 5.5: 선행 생각 끄기
client.messages.create(model="claude-sonnet-5-5", max_tokens=4096,
    thinking={"type": "between_tools"},
    output_config={"effort": "medium"}, messages=msgs)
```
- 업그레이드 코드 점검: 기존에 `thinking={"type":"disabled"}`를 쓰던 호출이 Opus 5.5나 Sonnet 5.5로 바뀌면 400 오류가 나므로 분기 처리를 넣는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `disabled` | thinking 전체 끔(허용 모델만) |
| `between_tools` | Sonnet 5.5에서 선행 thinking만 끔, 진행 업데이트는 유지 |
| `adaptive` | 모델이 필요에 따라 생각 |
| [effort 낮추기](#thinking-steering-prompt) | 모델이 허용하는 모든 곳에서 쓰는 우선 수단 |

## 더 읽을거리
- [Thinking (Anthropic 문서)](https://platform.claude.com/docs/en/build-with-claude/thinking) — 모델별 구성표.
- [Troubleshooting thinking](https://platform.claude.com/docs/en/build-with-claude/thinking-troubleshooting) — 400 오류 대응.
