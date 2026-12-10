# 검색 실패 로그

> 도구 검색이 **아무것도 못 찾았거나 엉뚱한 도구를 찾은 사례를 기록**해 도구 이름·설명을 개선한다. 빈 결과는 오류가 아니라 빈 배열이다.

## 쉽게 말하면
도서관에서 찾는 책이 없다고 한 질문을 모아 두면 어떤 책을 들여놓을지 알 수 있다.

## 자세히
(Claude 도구 검색 문서 직접 확인.)
- 문서: 일치하는 항목이 없으면 `tool_references`가 **빈 배열**인 결과를 돌려주며 오류가 아니다. 검색 자체 오류는 200 응답 본문의 `tool_search_tool_result_error`(`invalid_tool_input`, `unavailable`, `too_many_requests`).
- 문서 팁: **어떤 도구가 발견되는지 모니터링**해 설명을 다듬는다.
- 로그 항목(일반): 검색 질의(패턴/쿼리), 반환된 도구, 사용자의 원래 작업, 이후 모델이 호출한 도구. 빈 결과·반복 검색이 많은 질의를 우선 개선한다.

## 그림으로 보기
```mermaid
flowchart TD
  Q["검색 질의"] --> R{"결과 있음?"}
  R -->|없음| L["miss 로그"]
  L --> I["도구 설명 개선"]
```

## 예시
"환불" 검색이 비어 있으면 `payments_refund` 설명에 "환불" 키워드를 추가.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 빈 결과 | 정상 응답, 개선 신호 |
| 검색 오류 | 입력·가용성 문제 |

## 더 읽을거리
- [Claude Docs: Tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) — 직접 읽음.
