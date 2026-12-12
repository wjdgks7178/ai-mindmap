# 리랭커 모델

> 리랭커(reranker)는 **1차 검색이 가져온 후보 문서들을 질문과 함께 읽고 관련도 순으로 다시 줄 세우는 모델**이다. 보통 교차 인코더 구조이며, API로도 제공된다.

## 쉽게 말하면
1차 검색이 "후보 100명"을 뽑아 오면, 리랭커는 면접관처럼 **질문과 후보를 마주 앉혀 점수를 매겨** 상위 5명만 남긴다. 검색 자체는 빠르게, 정밀 판단은 소수에게만 한다.

## 자세히
(Cohere Rerank 문서 직접 읽음, 2026-12-12. 모델 이름·버전은 빨리 바뀐다.)
- **역할**: `query`와 `documents` 목록을 받아 의미 관련도가 높은 순으로 정렬. 문서는 의미 검색용 **1차 검색 후 후보 정렬** 단계에 쓴다.
- **호출(Cohere v2 예)**: `POST /v2/rerank`, 파라미터 `model`(예: `rerank-v5.0-pro`·`rerank-v5.0-fast`), `query`, `documents`(문자열 목록), `top_n`(반환 개수). 구조화 데이터는 레코드를 **YAML 문자열**로 바꿔 넣으면 성능이 좋다고 권한다.
- **응답**: 각 결과에 입력 목록의 0부터 시작하는 `index`와 `relevance_score`.
- **언어**: Rerank 5·4.0은 "fast"·"pro" 다국어 모델, 3.5는 다국어, 3.0은 영어 전용과 다국어 모델이 따로 있다. 100개 이상 언어 지원(언어별 성능 차 가능).
- **문서에 없는 것**: 최대 문서 수·문서당 토큰 한도·`top_n` 기본값은 이 페이지에 없다(공식 한도는 따로 확인).
- **원리(일반)**: [교차 인코더](#dual-encoder-vs-cross-encoder)가 질의·문서를 함께 처리. 오픈소스로는 SBERT의 MS MARCO 교차 인코더 등이 있다. 순서상 [RRF](#rrf-fusion) 융합 뒤, LLM 투입 전에 둔다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["질문"] --> R1["1차 검색: 후보 100개"]
  R1 --> RR["리랭커: 쌍별 점수"]
  RR --> T["top_n 5개"]
  T --> L["LLM 컨텍스트"]
```
```mermaid
flowchart TD
  A["빠르지만 거침: BM25·임베딩"] --> B["느리지만 정밀: 리랭커"]
  B --> C["후보 수를 줄여 비용 통제"]
```

## 예시
```python
res = co.rerank(model="rerank-v5.0-fast", query="연차 이월 규정",
                documents=chunks, top_n=5)
best = [chunks[r.index] for r in res.results]
```
Lost in the Middle을 피하려면 `top_n`을 작게 두고 중요한 것을 앞에 배치한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 리랭커 | 후보를 정밀 재정렬 |
| 임베딩 검색 | 후보 생성(빠름) |
| [RRF](#rrf-fusion) | 순위 합치기, 모델 없음 |
| LLM 리랭킹 | LLM에게 순위를 물음(비용↑) |

## 더 읽을거리
- [Cohere Rerank Overview](https://docs.cohere.com/docs/rerank-overview) — 호출 방식·언어 지원, 직접 읽음.
