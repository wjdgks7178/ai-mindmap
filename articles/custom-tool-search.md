# 커스텀 도구 검색 구현

> API가 제공하는 regex·BM25 검색 대신, **내가 만든 검색 로직(예: 임베딩 의미 검색)** 으로 도구를 찾아 주는 방식이다. 커스텀 도구가 `tool_reference` 블록을 돌려주면 API가 전체 정의로 확장해 준다.

## 쉽게 말하면
기본 제공 사서는 "책 제목의 단어 일치"로 찾아 준다. 내 사서를 직접 훈련시키면 "돈을 보내고 싶어요"라는 말에서 "이체 도구"를 찾아 주는 식으로 **뜻으로** 찾을 수 있다. 사서가 책 번호만 말하면 서고 직원(API)이 책을 가져다준다.

## 자세히
(출처: Claude API 문서 "Tool search tool"의 Custom tool search implementation 절을 열어 확인, 2026-12-03. 사용 모델·형식은 버전별로 다를 수 있다.)
- **방법**: 직접 만든 검색 도구를 일반 클라이언트 도구로 정의하고, Claude가 그것을 부르면 **표준 `tool_result`** 의 content 배열에 `tool_reference` 블록을 담아 돌려준다.
```json
{"type":"tool_result","tool_use_id":"toolu_your_tool_id",
 "content":[{"type":"tool_reference","tool_name":"discovered_tool_name"}]}
```
- **필수 조건**: 참조한 **모든 도구는 최상위 `tools` 파라미터에 정의가 있어야** 하며 보통 `defer_loading: true`다. 없으면 400 오류("Tool reference ... not found"). API가 반환된 참조를 내장 검색과 똑같이 확장한다.
- **내장 형식과 구분**: 문서가 보여 주는 `tool_search_tool_result`(서버 측 형식)는 Anthropic 내장 검색이 내부적으로 쓰는 형식이다. 커스텀 클라이언트 구현은 **항상 표준 `tool_result` + `tool_reference`** 를 쓴다.
- **쓸 이유**: 임베딩·의미 검색, 권한별 필터(사용자가 쓸 수 있는 도구만 노출), 사내 도구 카탈로그·메타데이터 활용, 사용 통계 기반 정렬 등 내장 변형이 못 하는 검색.
- **참고 자료**: 임베딩을 쓰는 완성 예제는 문서가 안내하는 "tool search with embeddings" 쿡북 레시피에 있다(이 글에서는 열어 보지 않음).
- **설계 요령(일반론)**: 검색 결과 수를 작게 유지, 접두어로 그룹화, 검색 자체가 실패하면 빈 결과가 아닌 명확한 오류 메시지, 검색 로그로 못 찾은 질의를 모아 도구 설명을 개선.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as Claude
  participant S as 내 검색 도구
  participant A as API
  C->>S: 질의: 송금하고 싶다
  S-->>C: tool_result [tool_reference: transfer_money]
  A->>A: tools 배열의 정의로 확장
  C->>C: transfer_money 호출
```
```mermaid
flowchart LR
  B["내장 검색: regex·BM25"] --> K["키워드 일치"]
  CU["커스텀 검색"] --> EM["임베딩·권한 필터·통계"]
```

## 예시
- 사내 도구 800개 중 사용자 권한에 맞는 도구만 후보로 삼아 임베딩 유사도 상위 5개의 `tool_reference`를 반환.
- 교육 활동: BM25 변형이 못 찾은 질의("돈 보내기")를 임베딩 기반 검색은 찾는지 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 커스텀 도구 검색 | 내 검색 로직 + `tool_reference` 반환 |
| 내장 tool search | Anthropic 서버가 regex·BM25 실행 |
| [defer_loading](#defer-loading) | 참조될 도구에 붙이는 설정 |
| [BM25 검색](#bm25-search) | 내장 검색 방식의 하나 |
| [도구 검색](#tool-search) | 상위 개념 |

## 더 읽을거리
- [Tool search tool — Custom tool search implementation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) — tool_reference 반환 방식과 제약(열어서 확인).
