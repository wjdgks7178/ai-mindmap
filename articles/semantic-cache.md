# 의미 기반 캐시 (semantic cache)

> 질문이 **글자는 달라도 의미가 비슷하면 이전 응답을 재사용**하는 캐시. 임베딩 유사도 임계값으로 판단한다.

## 쉽게 말하면
"비밀번호를 잊었어요"와 "패스워드 재설정 방법"은 글자가 달라도 같은 질문이다. 같은 FAQ 답을 내어 주는 안내 데스크 같은 방식이다.

## 자세히
(LiteLLM 캐싱 문서를 직접 읽었다.)
- LiteLLM은 Redis semantic, Valkey semantic, Qdrant semantic 같은 의미 기반 백엔드를 지원한다.
- **`similarity_threshold`**: 일치 기준. 코드 주석 설명은 "0 = 유사성 없음, 1 = 정확히 일치". 값을 높일수록 엄격하다.
- 임베딩 모델로 프롬프트를 비교하며 Redis semantic의 기본은 `text-embedding-ada-002`, `litellm.embedding()` 모델이면 쓸 수 있다.
- `semantic_cache_scope`: `"key"`(키·팀·조직 단위) 또는 `"end_user"`(최종 사용자 단위까지).
- 위험(일반 원칙): 임계값이 낮으면 **다른 질문에 틀린 답**을 줄 수 있고, 개인별 맥락이 다른 질문은 범위 분리가 필요하다.

## 그림으로 보기
```mermaid
flowchart TD
  Q["새 질문"] --> E["임베딩"]
  E --> S{"유사도 >= 임계값?"}
  S -->|예| H["저장된 응답 반환"]
  S -->|아니오| L["LLM 호출 + 저장"]
```

## 예시
사내 FAQ 챗봇에서 임계값을 높게(예: 0.9 이상으로 시험) 두고 정답률을 측정한 뒤 조정(숫자는 예시).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정확 일치 캐시 | 입력이 같아야 히트 |
| 시맨틱 캐시 | 의미가 비슷하면 히트 |
| [제공자 캐싱](#provider-prompt-caching) | 접두사 처리 재사용(응답이 아님) |

## 더 읽을거리
- [LiteLLM: Caching](https://docs.litellm.ai/docs/caching/all_caches) — 직접 읽음.
