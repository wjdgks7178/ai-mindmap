# 강제 호출의 제약

> `tool_choice`로 도구 호출을 강제(`any`/`tool`)할 수 있지만, **일부 모델과 설정에서는 지원되지 않거나 생각(thinking)을 건너뛰는** 제약이 있다. 그럴 땐 `auto` + strict 도구나 구조화 출력을 쓴다.

## 쉽게 말하면
"반드시 이 서식으로만 답하세요"라고 강제하면 답은 확실히 서식대로 나오지만, 직원이 생각하고 설명할 틈이 줄어든다. 게다가 어떤 직원(모델)은 "강제 지시"를 아예 받지 않는다.

## 자세히
(Anthropic 문서 *Define tools*, platform.claude.com, 2026-12 기준 직접 읽음)
- **`tool_choice` 4가지**: `auto`(기본, 호출 여부는 Claude가 결정), `any`(제공된 도구 중 **하나는 반드시** 호출), `tool`(**지정한 도구**를 반드시 호출), `none`(도구 호출 금지, `tools`가 없을 때의 기본).
- **지원되지 않는 경우**
  | 모델/설정 | 제약 | 대안 |
  |---|---|---|
  | 수동 확장 사고(`thinking: {type: "enabled"}`) | `any`·`tool`은 오류 | `auto` 또는 `none` |
  | Claude Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Fable 5.1, Mythos 5.1 | `any`·`tool`은 **400 오류** | `auto` + **strict tool use**, 또는 **구조화 출력** |
  `auto`와 `none`은 어디서나 동작한다.
- **강제하면 일어나는 일**: 응답이 **도구 호출로 시작**하므로 호출 앞의 자연어 설명이 나오지 않는다. **생각도 건너뛴다**(강제 호출을 받는 모델에서 응답이 `tool_use` 블록으로 시작하고 `thinking` 블록이 없음). 설명이나 생각이 필요하면 `auto`로 두고 사용자 메시지에 "이 도구를 사용해라"라고 지시한다.
- **보장 수단**: 강제를 지원하는 모델에서 `any` + `strict: true`를 쓰면 도구 호출과 스키마 준수를 모두 보장한다. 강제가 안 되는 모델에서는 `auto` + strict로 **입력이 스키마에 맞는 것**을 보장하고, 호출 선택은 프롬프트로 유도한다.
- **병렬 호출**: `any`/`tool`에서 `disable_parallel_tool_use: true`면 정확히 하나만 호출한다([병렬 도구 사용](#parallel-tool-use)).
- **설계 요령(해석)**: "항상 구조화된 결과가 필요"하면 구조화 출력, "여러 도구 중 하나를 꼭 쓰게"는 지원 모델에서만 `any`, 그렇지 않으면 프롬프트와 strict 조합.

## 그림으로 보기
```mermaid
flowchart TD
    Q["tool_choice"] --> A["auto: 모델이 결정"]
    Q --> Y["any: 아무 도구 하나 필수"]
    Q --> T["tool: 지정 도구 필수"]
    Q --> N["none: 호출 금지"]
    Y --> L["일부 모델: 400 오류"]
    T --> L
```
```mermaid
flowchart LR
    F["강제 호출"] --> S1["설명 문장 없음"]
    F --> S2["생각 블록 건너뜀"]
    F --> S3["일부 모델 미지원"]
    S3 --> ALT["대안: auto + strict / 구조화 출력"]
```

## 예시
- 분류 결과를 항상 `classify` 도구 입력 형태로 받고 싶을 때, 지원 모델이면 `tool_choice: {"type":"tool","name":"classify"}`, 미지원 모델이면 구조화 출력(고정 JSON)으로 대체.
- 교육 포인트: "항상 시키는 대로 하게 하는 스위치"는 없다 — 모델별 제약을 문서에서 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `auto` | 모델이 호출 여부 결정 |
| `any`/`tool` | 호출 강제(모델별 제약) |
| strict tool use | 입력이 스키마에 맞음을 보장 |
| [구조화 출력](#structured-outputs) | 응답 자체를 고정 JSON으로 |

## 더 읽을거리
- [Define tools (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) — tool_choice와 지원 표(직접 읽음).
