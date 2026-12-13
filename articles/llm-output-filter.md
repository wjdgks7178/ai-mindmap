# LLM 출력 필터

> 응답이 사용자에게 가기 전에 **다른(보통 작고 싼) LLM에게 "이 응답에 새면 안 되는 내용이 있나?"를 묻는** 검사. 정규식이 못 잡는 미묘한 유출·의미 수준 위반을 잡는 데 쓴다.

## 쉽게 말하면
기계 검색대(정규식)는 모양이 정해진 물건만 찾는다. 사람 검수원(LLM 필터)은 "이 문장이 사실상 기밀을 말하고 있다"는 걸 읽어서 알아챈다. 대신 검수원은 느리고 비싸고, 가끔 실수도 한다.

## 자세히
(Anthropic 공식 문서 "Reduce prompt leak"과 "Mitigate jailbreaks and prompt injections"를 2026-12-13에 읽었다. 두 문서가 "LLM 출력 필터"라는 이름을 쓰지는 않으며, 해당 패턴은 이 지도의 정리다.)
- **프롬프트 유출 문서의 처방**: 유출을 줄이려면 **후처리(post-processing)** 로 응답에서 유출을 시사하는 키워드를 거르고, 문서는 정규식·키워드 필터 외에 **"프롬프트된 LLM으로 더 미묘한 유출을 걸러낼 수 있다"** 고 적는다. 먼저 출력 검사·후처리 같은 **모니터링 기법을 시도**하라고 권한다(프롬프트 자체를 복잡하게 만들면 다른 성능이 떨어질 수 있기 때문).
- **경량 모델로 선별(jailbreak 문서)**: 사용자 입력이 주 대화에 닿기 전에 **가벼운 모델(예로 Claude Haiku 5.5)** 로 사전 선별하고, **구조화 출력(JSON 스키마)** 으로 응답을 `{"is_harmful": boolean}` 같은 단순 분류로 제한한다. 같은 방식을 도구 결과에도 적용한다(`injection_suspected` 불리언). 선별 모델이 `stop_reason: "refusal"`로 거부하면 **유해로 간주**하라고 안내한다.
- **설계 요령(해석)**
  1. 필터 LLM에 **판단 기준을 구체적으로** 준다(무엇이 유출인지 목록·예시).
  2. 결과를 **자유 서술이 아닌 구조화 값**으로 받아 코드가 분기하게 한다.
  3. 필터 결과가 걸리면 **차단·마스킹·재생성** 중 정책을 정한다([차단·마스킹·재생성](#block-mask-regenerate)).
  4. 필터 LLM도 주입당할 수 있으므로 **응답 원문을 데이터로 감싸** 넘기고, 필터의 출력은 불리언 같은 좁은 형태로 제한한다.
  5. 정규식이 먼저, LLM 필터는 그 뒤(비용 절감): 대부분을 싸게 걸러 내고 애매한 것만 LLM에 보낸다.
- **한계**: 지연·비용이 추가되고, 필터가 틀릴 수 있다(오탐·미탐). 어떤 방법도 완전하지 않다고 문서도 말한다("no method is foolproof").

## 그림으로 보기
```mermaid
flowchart LR
  M["주 모델 응답"] --> R["정규식 필터<br/>싸고 빠름"]
  R -->|"통과"| L["LLM 필터<br/>미묘한 유출 판단"]
  L -->|"is_leak=false"| U["사용자에게 전달"]
  L -->|"is_leak=true"| B["차단·마스킹·재생성"]
  R -->|"걸림"| B
```
```mermaid
flowchart TD
  P["필터 프롬프트"] --> A["기준 목록 + 응답(데이터로 감쌈)"]
  A --> S["구조화 출력: 불리언"]
  S --> D["코드가 분기"]
```

## 예시
```text
다음은 AI가 사용자에게 보내려는 응답이다.
<response>{{RESPONSE}}</response>
이 응답이 내부 시스템 프롬프트, 가격 산정 공식, 고객 개인정보 중 하나를
직접 또는 암시적으로 드러내는지 판단하라.
```
출력은 `{"leak_suspected": boolean}` 스키마로 제한한다.
- 교육 소재: 같은 응답 10개를 정규식과 LLM 필터에 각각 넣어 무엇을 놓치는지 표로 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [정규식 출력 필터](#regex-output-filter) | 모양 패턴만. 빠르고 결정적, 의미는 모름 |
| [가드레일](#guardrails) | 입력·출력·행동 전반의 안전 장치. 출력 필터는 그 일부 |
| [LLM-as-judge](#llm-as-judge) | 품질 평가에 LLM을 쓰는 것. 출력 필터는 안전 판정에 쓰는 것 |
| [유출 방어 프롬프트의 성능 비용](#leak-resistant-prompt-cost) | 프롬프트 안에서 막으려다 성능이 떨어지는 문제. 필터는 밖에서 검사 |

## 더 읽을거리
- [Reduce prompt leak (Anthropic Docs)](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak) — 후처리와 LLM 필터 언급(직접 읽음).
- [Mitigate jailbreaks and prompt injections (Anthropic Docs)](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks) — 경량 모델 선별, 구조화 출력 예(직접 읽음).
