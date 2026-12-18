# 프롬프트로 도구 사용 유도

> 도구 호출을 `tool_choice`로 **강제**할 수 없거나 강제하면 생각·설명이 사라질 때, **`auto`를 유지한 채 프롬프트의 지시문으로 "이 도구를 써서 답하라"고 유도**하는 방법. Claude 문서가 권하는 대안이다.

## 쉽게 말하면
직원에게 "그 시스템을 반드시 열어라(강제)"고 시키면 아무 생각 없이 열기만 한다. "그 시스템을 사용해서 답해 줘, 왜 필요한지도 말해 줘"라고 부탁하면 이유를 설명하며 올바르게 쓴다. 부탁(유도)은 덜 강제적이지만 더 유연하다.

## 자세히
(Claude 문서 "Define tools"를 2026-12-18에 직접 읽음)
- **문서의 권고**: 모델이 도구 호출 앞에 자연어 맥락·설명을 주길 원하면서 특정 도구 사용도 요청하고 싶다면 `tool_choice: {"type": "auto"}`(기본)로 두고 **사용자 메시지에 명시적 지시**를 넣는다. 예: `What's the weather like in London? Use the get_weather tool in your response.`
- **언제 쓰나**: ① 강제를 지원하지 않는 모델(문서 기준 Opus 5.5·Sonnet 5.5 등은 `any`/`tool`에 400) ② 도구 호출 전 사고를 살리고 싶을 때(강제는 thinking을 건너뜀) ③ 호출 전 설명이 필요한 UX.
- **보강 수단**: `strict: true`로 호출될 때 입력이 스키마와 일치하도록 보장하고, 구조화 출력으로 최종 답의 형태를 고정한다. 문서도 "프롬프트는 `auto`가 어떤 도구를 고르는지에 여전히 영향을 준다"고 말한다.
- **지시문 작성 요령(해석)**: ① 도구 이름을 정확히 쓴다 ② "먼저 ~ 도구로 확인한 뒤 답하라"처럼 순서를 준다 ③ 도구를 쓰지 말아야 할 상황도 같이 적는다 ④ 도구 설명(description)에서 "언제 쓰는지"를 충실히 쓴다 — 문서는 설명을 "도구 성능에서 가장 중요한 요소"로 꼽고 도구당 최소 3~4문장을 권한다.
- **한계**: 유도는 **보장이 아니다.** 모델이 도구를 안 쓸 수 있으므로, 결과에서 `stop_reason: tool_use`가 왔는지 확인하고 없으면 재시도·검증하는 로직이 필요하다([stop_reason](#stop-reason)).
- **안정성 보강**: 도구 호출이 필수인 파이프라인이라면 호출이 없을 때 한 번 더 요청하거나, 구조화 출력(`output_config.format`)으로 결과 형태를 강제하는 설계를 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
    N["도구를 꼭 쓰게 하고 싶다"] --> Q{"모델이 강제를 지원하나?"}
    Q -->|"예, 생각·설명 불필요"| F["tool_choice: tool"]
    Q -->|"아니오 또는 생각·설명 필요"| A["auto + 프롬프트 지시"]
    A --> C["stop_reason == tool_use 확인"]
    C -->|"아니오"| R["재시도 또는 구조화 출력"]
```
```mermaid
sequenceDiagram
    participant U as 사용자
    participant M as 모델(auto)
    U->>M: 런던 날씨는? get_weather를 써서 답해.
    M-->>U: 날씨를 확인해 볼게요 (텍스트)
    M-->>U: tool_use(get_weather)
```

## 예시
```python
messages=[{"role":"user","content":"런던 날씨는? get_weather 도구를 써서 답해."}]
# tool_choice는 기본(auto)로 둔다
```
- 사내 챗봇이 "재고 확인 도구를 먼저 호출한 뒤에 답변하라"는 지시를 시스템 프롬프트에 넣고, 호출 누락을 로깅으로 감시.
- 교육 포인트: "강제(규칙)"와 "유도(교육)"는 사람 관리에서도 같은 트레이드오프.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 프롬프트 유도 | `auto` 유지, 지시문으로 호출 유도(보장 아님) |
| 도구 강제(`tool_choice`) | API가 호출을 강제(지원 모델 한정, 생각 건너뜀) |
| [strict tool use](#strict-tool-use) | 호출 입력의 스키마 준수를 보장 |
| [도구 설명 쓰기](#tool-description-writing) | 언제 쓰는지를 설명에 충실히 적는 기본기 |

## 더 읽을거리
- [Define tools (Claude 문서)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) — `auto`+지시문 대안, 강제 호출 제한, 설명 작성 권고를 확인.
