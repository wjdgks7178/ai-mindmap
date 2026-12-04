# 도구 응답 토큰 상한

> 도구가 돌려주는 결과가 컨텍스트를 터뜨리지 않도록 크기에 상한을 두고, 페이지네이션·필터·절단으로 나눠 받게 하는 설계. Claude Code의 기본 상한은 25,000토큰.

## 쉽게 말하면
도서관에서 "역사책 다 가져다줘"라고 하면 책상이 넘친다. "한 번에 10권까지, 다음 10권은 요청 시"라는 규칙이 있으면 책상(컨텍스트)이 유지된다. 거기에 "너무 많으니 주제를 좁혀 다시 찾아보세요"라는 안내가 붙으면 더 좋다.

## 자세히
(출처: Anthropic Engineering "Writing tools for agents"를 열어 확인, 2026-12-04.)
- **수단 조합**: 페이지네이션, 범위 선택, 필터링, 절단 + 합리적 기본값.
- **기본 상한**: "Claude Code는 도구 응답을 기본 25,000토큰으로 제한"(글 서술, 2026-12-04 시점 확인값 — 버전별로 바뀔 수 있음).
- **절단하면 안내를 붙인다**: 잘렸다는 사실과 "더 좁은 검색을 여러 번 하라" 같은 효율적 전략을 응답에 적어 에이전트를 유도한다.
- **왜 중요한가**: 큰 응답은 컨텍스트 낭비뿐 아니라 이후 추론 품질 저하(긴 컨텍스트에서 정보 묻힘)로 이어진다.
- **설계 팁**: `limit` 기본값 작게, `cursor`·`offset` 제공, 총 건수와 "더 있음" 표시, 필드 선택 인자.

## 그림으로 보기
```mermaid
flowchart TD
  Q["도구 호출"] --> S["결과 생성"]
  S --> L{"상한 초과?"}
  L -->|"아니오"| R["그대로 반환"]
  L -->|"예"| T["절단 + 안내문"]
  T --> N["좁혀서 재검색 / 다음 페이지"]
```
```mermaid
sequenceDiagram
  participant A as 에이전트
  participant T as 도구
  A->>T: search(q, limit=20)
  T-->>A: 20건 + next_cursor
  A->>T: search(q, cursor)
  T-->>A: 다음 20건
```

## 예시
절단 안내문 예: `결과 1,342건 중 앞 50건만 표시했습니다. 기간(start/end)이나 담당자 필터로 좁혀 다시 검색하세요.`
파라미터 예: `limit`(기본 20, 최대 100), `cursor`, `fields`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 토큰 상한 | 응답 크기를 제한 |
| [response_format 선택지](#response-format-enum) | 상세도를 호출자가 선택 |
| [도구 오류 메시지 설계](#tool-error-messages) | 실패 응답 안내 |
| [컨텍스트 엔지니어링](#context-engineering) | 컨텍스트 전반 관리 |

## 더 읽을거리
- [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) — "Optimizing tool responses for token efficiency" 절(열어서 확인).
