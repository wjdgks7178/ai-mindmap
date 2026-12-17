# 응답 형식 파라미터

> 도구에 `response_format` 같은 파라미터(`concise` / `detailed`)를 두어 **에이전트가 응답의 자세한 정도를 고르게** 하는 설계. 필요한 때만 자세히 받아 토큰을 아낀다.

## 쉽게 말하면
회의록을 요청할 때 "한 줄 요약"과 "전체 속기록"을 고르게 해 주는 것과 같다. 처음엔 요약으로 훑고, 필요한 건만 전체를 요청하면 비용이 준다.

## 자세히
(Anthropic Engineering, *Writing effective tools for agents*, 2025-09-11 — 직접 읽음)
- **구현**: `response_format` 열거형(`DETAILED` / `CONCISE`)을 추가한다. 자세한 응답에는 **후속 도구 호출에 필요한 ID**를 포함하고, 간결한 응답에는 내용 위주로 담는다.
- **효과(글의 Slack 예시)**: 자세한 응답 **206토큰**, 간결한 응답 **72토큰** — 약 3분의 1.
- **함께 쓰는 토큰 효율 장치**: 페이지 나누기, 범위 선택, 필터링, 잘라내기에 합리적 기본값. Claude Code는 도구 응답을 기본 25,000토큰으로 제한한다. 잘라낼 때는 더 좁은 검색을 하라는 안내 문구를 넣는다.
- **기본값 선택(해석)**: 대부분의 호출이 탐색이라면 기본은 concise, 상세 모드는 에이전트가 필요하다고 판단할 때 요청. 평가에서 중복 호출이 많이 보이면 페이지 크기나 기본 형식을 조정한다(글: 중복 호출은 페이지 처리·토큰 한도 조정 신호).
- **구조(XML·JSON·Markdown)도 성능에 영향**을 주므로 평가로 선택.
- **주의**: 모드가 너무 많으면 에이전트가 고르는 데 혼란을 겪는다. 2단계(간결/자세히) 정도로 단순하게 유지.

## 그림으로 보기
```mermaid
flowchart TD
    A["에이전트 호출"] --> Q{"response_format?"}
    Q -->|"concise 72토큰"| C["핵심 내용만"]
    Q -->|"detailed 206토큰"| D["내용 + 후속 호출용 ID"]
    C --> N["필요하면 detailed로 재호출"]
```
```mermaid
flowchart LR
    T["큰 결과"] --> P["페이지 나누기"]
    T --> F["필터"]
    T --> Tr["잘라내기 + 안내문"]
```

## 예시
```json
{"name":"search_messages","input_schema":{"properties":{"query":{"type":"string"},"response_format":{"type":"string","enum":["concise","detailed"],"description":"concise: 본문만. detailed: 채널 ID·스레드 ID 포함(후속 호출용)."}}}}
```
- 교육 포인트: 에이전트 비용의 상당 부분이 "도구가 돌려주는 글자 수"라는 점.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 응답 형식 파라미터 | 호출 시점에 자세한 정도 선택 |
| [도구 응답 설계](#tool-response-design) | 응답 설계 전반 |
| [최대 출력 토큰](#output-token-limit) | 모델 응답의 길이 상한 |
| [구조화 출력](#structured-outputs) | 모델 출력을 JSON 스키마로 고정 |

## 더 읽을거리
- [Writing effective tools for agents (Anthropic)](https://www.anthropic.com/engineering/writing-tools-for-agents) — 206 vs 72토큰 예시(직접 읽음).
