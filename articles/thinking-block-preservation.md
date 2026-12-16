# 생각 블록 보존 규칙

> 멀티턴·도구 사용에서 **이전 응답의 `thinking` 블록을 수정 없이 API에 되돌려 보내야** 한다. 이전 턴의 사고를 컨텍스트에 남길지(keep-all)는 모델마다 다르다.

## 쉽게 말하면
요리 도중 재료를 가지러 간 요리사가 돌아왔을 때, 내가 쓰던 레시피 메모(사고)를 그대로 돌려줘야 이어서 요리할 수 있다. 메모를 고치거나 빼 버리면 흐름이 끊긴다.

## 자세히
(Claude 문서 "Thinking", 2026-12-16 확인.)
- **도구 호출 때**: 도구 결과를 돌려줄 때 어시스턴트 메시지의 사고 블록을 `tool_use` 블록과 함께 **완전하고 수정 없이** 보낸다. 이유: ① 추론 연속성(도구를 요청하게 된 단계별 추론 유지), ② 도구 결과가 user 메시지로 오지만 하나의 이어진 추론 흐름이므로.
- 수정된 사고 블록은 **400 오류**로 거부된다(예외: omitted 블록의 빈 `thinking` 필드에 넣은 텍스트는 무시).
- 필터링 주의: `block.type == "thinking"`만 걸러 되돌리면 `redacted_thinking` 블록이 조용히 빠져 프로토콜이 깨진다 → 둘 다 포함.
- **모델별 기본 보존**: *모든 이전 턴 유지* — Opus 4.5 이후 Opus, Sonnet 4.6 이후 Sonnet, Haiku 5.5, Fable·Mythos 5 계열 등. *진행 중인 턴만 유지(last-turn-only)* — 그 이전 Opus·Sonnet과 Haiku 4.5 이하. last-turn-only 모델에서는 이전 블록을 API가 자동으로 걸러 주므로 직접 지울 필요가 없다.
- 비용·컨텍스트: keep-all 모델에서는 이전 턴의 사고가 컨텍스트에 남아 **입력 토큰으로 청구**되고 캐시도 된다. 긴 에이전트 세션은 사고가 누적되므로 컨텍스트 창을 그에 맞춰 관리하고, 필요하면 `clear_thinking_20251015` 컨텍스트 편집으로 정리한다.
- 모델을 바꿀 때도 블록을 직접 지우지 않는다: API가 읽을 수 없는 블록은 과금 없이 버린다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant 앱
  participant API
  API-->>앱: thinking 블록 + tool_use
  앱->>앱: 도구 실행
  앱->>API: thinking(수정 없이) + tool_use + tool_result
  API-->>앱: 이어서 추론한 최종 응답
```

## 예시
```python
messages.append({"role": "assistant", "content": response.content})  # thinking 포함 그대로
messages.append({"role": "user", "content": [tool_result]})
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| keep-all 모델 | 이전 턴 사고가 컨텍스트에 남음 |
| last-turn-only 모델 | 새 사용자 메시지 때 이전 사고 제거 |
| redacted_thinking | 안전 처리된 사고 블록, 함께 되돌려야 함 |

## 더 읽을거리
- [Thinking (Claude 문서)](https://platform.claude.com/docs/en/build-with-claude/thinking) — 보존 규칙과 모델별 표.
