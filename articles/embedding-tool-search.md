# 임베딩 도구 검색

> 내장 regex·BM25 대신 **임베딩 유사도로 도구를 찾고, 그 결과를 `tool_reference` 블록으로 돌려주는 직접 구현**한 도구 검색.

## 쉽게 말하면
키워드로 못 찾던 "소득세 돌려받기"를 "세금 환급" 설명서에서 의미로 찾아 주는 도서 검색이다.

## 자세히
(Claude 도구 검색 문서 직접 확인.)
- 문서: **직접 만든 도구 검색**을 임베딩이나 의미 검색으로 구현할 수 있고, 커스텀 도구가 일반 `tool_result`의 content에 **`tool_reference` 블록**을 담아 반환한다. 참조한 도구는 최상위 `tools`에 정의돼 있어야 한다(보통 `defer_loading: true`).
- 문서는 임베딩을 쓰는 **cookbook 예제**를 안내한다(이 글에서 열어 보지 않음).
- 구현(일반): 도구 이름·설명을 임베딩해 벡터 저장소에 두고 질의 임베딩과 유사한 상위 k개 도구 이름을 반환.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as Claude
  participant S as 내 검색 도구
  C->>S: 자연어 질의
  S->>S: 임베딩 유사도 상위 k
  S-->>C: tool_result [tool_reference...]
```

## 예시
도구 수천 개를 가진 사내 플랫폼에서 의미 검색으로 후보를 좁힌다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 내장 regex/BM25 | 키워드 |
| 임베딩 검색 | 의미, 직접 구현 |

## 더 읽을거리
- [Claude Docs: Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) — 직접 읽음.
