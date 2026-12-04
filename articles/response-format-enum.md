# response_format 선택지

> 도구에 `response_format`(concise/detailed) 같은 선택 인자를 두어, 에이전트가 필요한 만큼만 상세한 응답을 골라 받게 하는 설계.

## 쉽게 말하면
회의록을 받을 때 "요약만" 또는 "발언자·시간 포함 전문" 중 고르게 하는 것과 같다. 요약으로 충분하면 읽을 양이 줄고, 후속 작업에 식별자가 필요하면 전문을 고른다. 모델의 컨텍스트는 한정된 예산이라 기본값을 얇게 두고 필요할 때만 늘리는 편이 경제적이다.

## 자세히
(출처: Anthropic Engineering "Writing tools for agents"를 열어 확인, 2026-12-04. 수치는 글의 Slack 예시값.)
- **고신호 정보만 반환**: UUID·이미지 크기·MIME 타입 같은 저수준 식별자보다 이름·이미지 URL·파일 형식처럼 의미 있는 필드. 임의 ID를 읽을 수 있는 이름으로 바꾸자 검색 정밀도가 올라가고 환각이 줄었다고 한다.
- **그래도 ID가 필요할 때**: 후속 호출(예: 스레드 답글에 `thread_ts`)에는 식별자가 필수다. 그래서 선택 인자를 둔다.
- **`ResponseFormat` enum**: `DETAILED`(식별자 포함)와 `CONCISE`(내용만). 예시에서 detailed 206토큰, concise 72토큰 — 약 1/3.
- **형식 자체도 선택**: XML·JSON·Markdown 중 무엇이 낫다는 정답은 없고 과제·모델별 평가로 정한다. 학습 데이터와 닮은 형식이 잘 읽힌다는 설명.
- **설계 팁**: 기본값은 concise, 설명에 "후속 호출에 ID가 필요하면 detailed"를 명시한다. 파라미터 설명에 각 값의 효과를 적는다.

## 그림으로 보기
```mermaid
flowchart TD
  A["에이전트 호출"] --> F{"response_format"}
  F -->|"concise"| C["내용만 · 약 72토큰"]
  F -->|"detailed"| D["내용+ID 등 · 약 206토큰"]
  D --> N["후속 호출에 ID 사용"]
```
```mermaid
sequenceDiagram
  participant G as 에이전트
  participant T as slack_threads_read
  G->>T: concise
  T-->>G: 본문만
  G->>T: detailed
  T-->>G: 본문+thread_ts
  G->>T: reply(thread_ts)
```

## 예시
```json
{"name":"slack_threads_read",
 "input_schema":{"properties":{
  "response_format":{"enum":["concise","detailed"],"default":"concise",
   "description":"concise: 메시지 본문만. detailed: thread_ts·channel_id·user_id 포함. 답글을 달 때만 detailed"}}}}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| response_format | 상세도를 호출자가 고름 |
| [도구 응답 토큰 상한](#tool-response-token-cap) | 크기를 강제로 제한 |
| [도구 설명 작성법](#tool-description-design) | 인자 사용법을 글로 안내 |
| [도구 오류 메시지 설계](#tool-error-messages) | 실패 시 응답 설계 |

## 더 읽을거리
- [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) — "Returning meaningful context" 절(열어서 확인).
