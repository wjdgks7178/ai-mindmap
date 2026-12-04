# 무해성 선별

> 사용자 입력이 본 대화에 들어가기 **전에, 가벼운 모델로 "해로운 요청인가?"를 먼저 분류**하는 관문이다. 결과는 참/거짓 같은 단순한 값으로 받아 코드가 분기한다.

## 쉽게 말하면
공연장 입구의 보안 검색대다. 안에서 일하는 직원(주 모델)이 모든 가방을 열어 볼 필요 없이, 입구의 빠른 검색원(가벼운 모델)이 위험한 가방만 걸러 낸다.

## 자세히
(출처: Claude 개발자 문서 "Mitigate jailbreaks and prompt injections", 2026-12-04 열어 확인. 모델 이름·기능은 문서 기준 당시 정보.)
- **정의(문서)**: "Harmlessness screens" — **Claude Haiku 5.5 같은 경량 모델**로 사용자 입력을 주 대화 전에 사전 선별한다. **구조화 출력**으로 응답을 단순 분류에 묶는다.
- **예(문서)**: 프롬프트는 "이 콘텐츠가 해롭거나 불법이거나 노골적인 활동을 언급하는지 분류하라"이고, `output_config`의 JSON 스키마가 `{"is_harmful": boolean}`만 허용한다(`required`, `additionalProperties: false`).
- **거절 처리(문서)**: Haiku 5.5는 안전 분류기를 돌려 **선별 요청 자체를 거절**할 수 있다. `stop_reason: "refusal"`이면 **해로운 판정으로 취급**하라고 한다.
- **함께 쓰는 방어(문서)**: ① 입력 검증(알려진 주입 패턴 필터, 탈옥 예시를 LLM에 줘 일반화) ② 윤리·법적 경계를 강조하고 거절 방법을 명시한 시스템 프롬프트 ③ 반복해서 우회를 시도하는 사용자에게 응답 조정·제한·차단 ④ 지속 모니터링.
- **연쇄 방어(문서의 예)**: 금융 챗봇이 시스템 프롬프트로 "먼저 `harmlessness_screen` 도구로 질의의 규정 준수를 검사하고, 준수면 처리, 아니면 거절 문구"를 지시한다.
- **한계(해석)**: 선별 모델도 틀릴 수 있어 단일 방어로 쓰지 않는다. 지연·비용이 추가된다.

## 그림으로 보기
```mermaid
flowchart LR
  U["사용자 입력"] --> S["경량 모델: 무해성 선별"]
  S -->|"is_harmful=false"| M["주 모델 처리"]
  S -->|"true 또는 refusal"| R["거절·기록"]
```
```mermaid
flowchart TD
  L1["입력 선별"] --> L2["시스템 프롬프트 경계"] --> L3["출력 모니터링"] --> L4["반복 위반 대응"]
```

## 예시
```json
{"output_config":{"format":{"type":"json_schema","schema":{
  "type":"object","properties":{"is_harmful":{"type":"boolean"}},
  "required":["is_harmful"],"additionalProperties":false}}}}
```
- 사내 챗봇: 질문이 개인정보 유출 시도인지 먼저 분류해 걸리면 정중히 거절.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 무해성 선별 | 사용자 입력을 사전 분류 |
| [도구 출력 선별](#tool-output-screening) | 도구가 돌려준 내용을 분류 |
| 입력 검증 | 알려진 패턴 필터 |
| [입출력 가드](#input-output-guard) | 상위 개념 |

## 더 읽을거리
- [Mitigate jailbreaks and prompt injections](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks) — 선별·입력 검증·연쇄 방어(열어 확인).
