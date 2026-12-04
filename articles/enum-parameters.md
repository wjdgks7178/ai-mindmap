# 열거형 파라미터

> 자유 문자열 대신 JSON Schema의 `enum`으로 허용 값을 미리 정해 두어, 모델이 존재하지 않는 값을 지어내거나 철자를 틀리는 실수를 막는 인자 설계.

## 쉽게 말하면
설문지에서 "직업을 쓰세요"는 온갖 답이 나오지만 "① 학생 ② 직장인 ③ 자영업" 중 고르게 하면 데이터가 깨끗하다. 도구 인자도 선택지를 주면 모델이 헷갈릴 여지가 줄어든다.

## 자세히
(출처: Claude API 문서 "Define tools", Anthropic "Building effective agents" 부록, Writing tools for agents를 열어 확인, 2026-12-04.)
- **형식**: `input_schema`의 속성에 `"enum": ["celsius","fahrenheit"]`. 문서 예시의 `unit` 인자가 그렇다.
- **효과**: 허용 값이 목록에 보이므로 선택이 쉽고, 오타·비표준 값이 줄어든다. 같은 맥락에서 `response_format`(concise/detailed)도 enum이다.
- **poka-yoke 관점**: Anthropic은 "인자를 바꿔 실수를 하기 어렵게 만들라"고 한다(절대경로 강제가 대표 사례). enum은 값 범위를 구조로 막는 가장 단순한 방법이다.
- **함께 쓸 것**: 각 값의 의미를 `description`에 적고, 복잡한 입력은 `input_examples`(API 문서: 예시 하나당 입력 토큰 약 100~200)를 쓴다. 문서는 설명이 성능에 가장 큰 요소이며 도구당 3~4문장 이상을 권한다.
- **엄격 모드**: `strict: true`(strict tool use)를 쓰면 입력이 스키마를 지키는 것을 보장할 수 있다고 문서가 안내한다.
- **주의(내 의견)**: 선택지가 수십 개로 늘면 enum이 오히려 컨텍스트를 먹는다. 그때는 검색 도구로 먼저 후보를 얻게 한다.

## 그림으로 보기
```mermaid
flowchart LR
  F["자유 문자열 status"] --> X["done / finished / 완료 …<br/>값 제각각"]
  E["enum open, closed"] --> Y["허용 값만 통과"]
```
```mermaid
flowchart TD
  I["인자 입력"] --> V{"enum 안에 있음?"}
  V -->|"예"| R["실행"]
  V -->|"아니오"| ER["오류: 허용 값 open, closed 중 선택"]
  ER --> I
```

## 예시
```json
{"name":"tickets_search",
 "input_schema":{"type":"object","properties":{
  "status":{"type":"string","enum":["open","closed","pending"],
   "description":"티켓 상태. 미해결 조회는 open"}},
  "required":["status"]}}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| enum | 값의 후보를 제한 |
| [절대경로 강제](#absolute-path-rule) | 형식 모호성 제거 |
| [response_format 선택지](#response-format-enum) | enum을 응답 상세도에 쓴 사례 |
| [실수 방지형 도구 설계](#poka-yoke-tools) | 상위 원칙 |

## 더 읽을거리
- [Claude API: Define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) — enum 예시, 모범 사례, input_examples(열어서 확인).
- [Building effective agents — Appendix 2](https://www.anthropic.com/engineering/building-effective-agents) — poka-yoke 원칙(열어서 확인).
