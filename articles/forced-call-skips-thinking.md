# 강제 호출은 생각을 건너뜀

> Claude API에서 `tool_choice`를 **`any`나 `tool`로 도구 호출을 강제하면**, 응답이 **곧바로 `tool_use` 블록으로 시작**하고 모델이 도구를 부르기 전에 생각(thinking)하거나 설명 텍스트를 쓰지 않는다. 일부 최신 모델(문서 기준 Opus 5.5·Sonnet 5.5 등)은 아예 강제 호출을 거절(400 오류)한다.

## 쉽게 말하면
"지금 당장 이 버튼 눌러!"라고 다그치면 직원은 상황을 살필 겨를 없이 버튼부터 누른다. 반대로 "필요하면 버튼을 누르세요, 누르기 전에 이유를 말해 주세요"라고 하면 생각하고 설명한 뒤 누른다. 강제는 빠르지만 생각 과정이 사라진다.

## 자세히
(Claude 문서 "Define tools"의 Controlling Claude's output 절을 2026-12-18에 직접 읽음. 모델별 지원은 자주 바뀌므로 최신 문서 확인)
- **`tool_choice` 네 가지**: `auto`(기본, 모델이 판단), `any`(도구 중 하나는 반드시), `tool`(특정 도구 강제), `none`(도구 사용 금지; `tools`가 없을 때 기본).
- **강제 시 응답**: `any`·`tool`이면 API가 응답을 **도구 호출로 시작**하게 한다. 그래서 자연어 설명이 `tool_use` 앞에 나오지 않는다(요청해도). 문서는 이것이 성능을 떨어뜨리지 않는다고 시험 결과를 말한다.
- **생각도 건너뜀**: 강제 호출을 받아들이는 모든 모델에서 응답이 `tool_use`로 시작하고 **`thinking` 블록이 없다.** 생각한 뒤 호출하게 하려면 `auto` + 프롬프트 지시를 쓴다.
- **지원 제한(문서 표)**
  | 모델·설정 | 제한 |
  |---|---|
  | 수동 확장 사고(`thinking: {type: "enabled"}`) | `any`·`tool`은 **오류** → `auto`·`none` 사용 |
  | Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Fable 5.1, Mythos 5.1 | `any`·`tool`은 **400 오류**. 대안: `auto` + **strict tool use**(스키마 보장) 또는 **구조화 출력**. `none`은 가능 |
  적응형 사고는 그 자체로 강제 호출을 막지 않으며(Opus 5, Haiku 5.5처럼 사고가 기본인 모델도 허용), 다만 강제 호출은 생각을 건너뛴다.
- **캐시 영향**: 프롬프트 캐싱을 쓸 때 `tool_choice`를 바꾸면 **메시지 블록의 캐시가 무효화**된다(도구 정의·시스템 프롬프트 캐시는 유지, 메시지는 재처리).
- **보장하고 싶을 때**: 강제를 지원하는 모델에서 `any` + `strict: true`로 "도구 하나는 반드시 호출 + 입력이 스키마와 일치"를 보장.
- **권장 대안**: 설명과 사고가 필요하면 `auto`에서 "What's the weather like in London? Use the get_weather tool in your response."처럼 **사용자 메시지로 지시**.

## 그림으로 보기
```mermaid
flowchart TD
    C{"tool_choice"} -->|"auto"| A["텍스트·생각 후 필요 시 도구 호출"]
    C -->|"any / tool"| F["즉시 tool_use로 시작<br/>설명·thinking 없음"]
    C -->|"none"| N["도구 호출 안 함"]
    F -.-> X["일부 최신 모델: 400 오류"]
```
```mermaid
flowchart LR
    G["도구 호출을 보장하고 싶다"] --> S["auto + strict tool use<br/>+ 프롬프트로 유도"]
    G --> O["구조화 출력으로 JSON 형태 고정"]
```

## 예시
```python
# 강제 지원 모델에서만 동작
client.messages.create(..., tool_choice={"type": "tool", "name": "get_weather"})
# 강제 미지원 모델에서의 대안
client.messages.create(..., tool_choice={"type": "auto"},
    messages=[{"role": "user", "content": "런던 날씨는? get_weather 도구를 써서 답해."}])
```
- 분류 파이프라인에서 항상 `classify` 도구를 호출시키려던 코드가 모델 교체 후 400 오류 → `auto` + 프롬프트 + `strict`로 전환.
- 교육 포인트: "AI에게 반드시 도구를 쓰라고 강제"하는 것과 "쓰도록 유도"하는 것의 차이, 그리고 모델 업그레이드 시 호환성 점검.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `tool_choice: auto` | 모델이 판단, 생각·설명 가능 |
| `tool_choice: tool`·`any` | 도구 호출 강제, 생각 건너뜀, 일부 모델 불가 |
| [strict tool use](#strict-tool-use) | 호출될 때 입력이 스키마와 일치하도록 보장 |
| [구조화 출력](#json-mode-vs-structured-outputs) | 최종 응답을 JSON 형태로 고정 |

## 더 읽을거리
- [Define tools (Claude 문서)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) — `tool_choice` 옵션, 모델별 제한 표, 생각 건너뜀, 캐시 무효화 노트를 확인.
