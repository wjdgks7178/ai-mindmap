# 시맨틱 캐시 범위

> LiteLLM의 `semantic_cache_scope`는 **캐시 공유 범위를 `key`(키·팀·조직) 또는 `end_user`(최종 사용자까지)** 로 나눈다. 다른 사용자의 응답이 섞이는 것을 막는다.

## 쉽게 말하면
공용 FAQ 게시판은 모두가 같은 답을 보지만, 개인 상담 기록은 본인만 보게 하는 구분이다.

## 자세히
(LiteLLM 문서 직접 확인.)
- `semantic_cache_scope`: `"key"`(키·팀·조직 단위) 또는 `"end_user"`(최종 사용자 단위까지).
- 개인별 맥락(주문 내역, 계정 정보)이 답에 들어가는 질문은 `end_user`로 분리해야 **다른 사용자에게 개인 응답이 나가는 일**을 막는다(일반 원칙).
- 공통 FAQ는 `key`로 공유해 적중률을 높인다.

## 그림으로 보기
```mermaid
flowchart TD
  Q["질문"] --> S{"scope"}
  S -->|key| K["키 단위 공유"]
  S -->|end_user| E["사용자별 분리"]
```

## 예시
주문 조회 챗봇은 end_user 범위, 사내 정책 FAQ는 key 범위.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| key | 공유 많음 |
| end_user | 분리 강함 |

## 더 읽을거리
- [LiteLLM: Caching](https://docs.litellm.ai/docs/caching/all_caches) — 직접 읽음.
