# Responses API vs Chat Completions

> OpenAI의 두 요청 형식이다. **Chat Completions**는 `messages` 배열을 주고 `choices[].message`를 받는 기존 방식, **Responses**는 타입이 있는 **Items**를 입력·출력으로 쓰고 내장 도구와 상태 관리를 갖춘 새 방식이다. OpenAI 문서는 새 프로젝트에 Responses를 권하고 Chat Completions도 계속 지원한다고 밝힌다.

## 쉽게 말하면
Chat Completions는 **대화록 전체를 매번 다시 건네는** 편지 방식이다. Responses는 "이전 응답 번호 이어서"라고 말할 수 있고, 검색·파일 읽기 같은 **도구를 서버 쪽에 이미 갖춘** 비서다.

## 자세히
OpenAI "Migrate to Responses" 문서(열어 확인, 2026-12 기준):
- **권고**: 새 프로젝트는 Responses. 장점: 한 요청에서 여러 도구(내장 도구·원격 MCP·사용자 함수)를 부르는 **에이전트 루프**, 웹 검색·파일 검색·코드 인터프리터·컴퓨터 사용·이미지 생성·MCP 내장, 추론 모델에서 더 좋은 결과와 내부 테스트의 **40~80% 더 나은 캐시 활용**, `store: true`로 턴 사이 추론·도구 맥락 유지.
- **Items vs messages**: Chat Completions는 `choices[].message`, Responses는 `output` 배열의 Items(`message`, `reasoning`, `function_call` 등)이며 `type`별로 처리한다.
- **instructions**: 상시 규칙은 `input`의 `developer` 메시지, 한 턴용은 최상위 `instructions`.
- **상태 관리**: Chat Completions는 대화를 직접 다시 보내야 한다. Responses는 `previous_response_id`로 연결하거나 출력 Items를 직접 재생하거나 Conversations API를 쓴다. **`previous_response_id`는 비용을 줄이지 않는다** — 이전 입력 토큰도 입력으로 청구된다.
- **기타 차이**: `n` 매개변수 없음(후보 여러 개는 따로 요청), `response_format`→`text.format`, 스트리밍은 `response.output_text.delta` 같은 타입 이벤트, 함수 정의 구조와 `call_id` 연결 방식 변경. Assistants API는 **2026-08-26 종료**됐다.
- **호환 서버와의 관계**: Ollama는 `/v1/responses`를 **상태 없는 방식만** 지원한다(`previous_response_id`·`conversation` 없음). → 상태 기능에 의존하면 서버를 바꿀 때 문제가 된다([부분 호환](#partial-compatibility)).
- **이전 권고(문서)**: 한 사용자 흐름씩, 텍스트 생성부터 옮기고, 동작·지연·토큰·오류를 비교한 뒤 트래픽을 늘린다. 무상태/ZDR 구성은 `store: false`와 암호화된 추론 항목 재생.

## 그림으로 보기
```mermaid
flowchart LR
  subgraph Chat Completions
    a1["messages 전체 재전송"] --> a2["choices[].message"]
  end
  subgraph Responses
    b1["input + previous_response_id"] --> b2["output: Items 배열"]
  end
```
```mermaid
flowchart TD
  R["Responses 장점"] --> R1["내장 도구"]
  R --> R2["에이전트 루프"]
  R --> R3["상태 유지 store"]
  R --> R4["캐시 활용↑ (내부 테스트)"]
```

## 예시
- 기존 챗봇이 Chat Completions로 잘 돌고 있으면 급히 옮길 필요는 없다. 새 에이전트(웹 검색+파일 검색)는 Responses로 시작하는 편이 코드가 단순하다.
- 이전 응답 연결: `client.responses.create(model=..., input="이어서", previous_response_id=prev.id)` — 비용 절감은 아님을 기억.

## 헷갈리는 것과 비교
| 개념 | Chat Completions | Responses |
|---|---|---|
| 입력 | `messages` | `input` Items + `instructions` |
| 출력 | `choices[].message` | `output` Items |
| 상태 | 직접 재전송 | `previous_response_id`·Conversations |
| 내장 도구 | 없음(직접 구현) | 웹 검색·파일 검색 등 |
| [OpenAI 호환 서버](#openai-compatible-api) | 가장 폭넓게 지원 | 지원 범위가 좁을 수 있음 |

## 더 읽을거리
- [Migrate to Responses — OpenAI](https://developers.openai.com/api/docs/guides/migrate-to-responses) — 권고와 차이점(열어 확인)
- [Ollama — OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility) — 상태 없는 Responses만 지원(열어 확인)
