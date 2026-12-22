# RAG에서의 MMR

> 벡터 검색은 질의와 가장 가까운 문서 청크를 뽑는데, 이들이 **거의 같은 내용의 중복**이기 쉽다. MMR(최대 한계 관련성)은 관련성은 유지하면서 **이미 고른 청크와 겹치는 청크는 건너뛰어** LLM에게 줄 맥락을 다양하게 만든다.

## 쉽게 말하면
"출장 규정" 질문에 대한 검색 결과 5개가 모두 같은 규정집의 같은 문단 변형이라면, LLM은 같은 말을 다섯 번 읽는다. MMR은 첫 번째로 가장 관련 있는 청크를 고르고, 두 번째부터는 "관련 있으면서 첫 번째와 다른 내용"을 고른다. 한정된 컨텍스트 창에 서로 다른 근거를 담는 방법이다.

## 자세히
(LangChain `VectorStore.max_marginal_relevance_search` 레퍼런스 직접 확인 + 검색 결과의 Google Bigtable 가이드 요약)
- **API(LangChain 기준)**: `max_marginal_relevance_search(query, k=4, fetch_k=20, lambda_mult=0.5)`.
  - `k`(기본 4): 최종 반환 문서 수.
  - `fetch_k`(기본 20): MMR이 고르기 전에 **후보로 먼저 가져오는 문서 수**.
  - `lambda_mult`(기본 0.5): 0~1. **0에 가까우면 다양성 우선, 1에 가까우면 관련성 우선(다양성 최소)**.
- **동작 순서**: ① 질의 임베딩으로 `fetch_k`개를 유사도 검색 ② 그 후보들 안에서 MMR 그리디로 `k`개 선택(관련성과 이미 고른 것과의 유사도를 `lambda_mult`로 균형).
- **설정 팁**: `fetch_k`는 `k`보다 커야 다양화할 여지가 있다(Bigtable 가이드의 권고). 리트리버로 쓸 때는 `search_type="mmr"`과 `search_kwargs={"k":..., "fetch_k":..., "lambda_mult":...}`로 같은 인자를 넘긴다(검색 결과 요약; 버전·통합에 따라 기본값이 다를 수 있음).
- **효과(일반론, 직접 실험 없음)**: 중복 청크가 줄어 컨텍스트 창이 효율적으로 쓰이고, 질문이 여러 측면을 요구할 때 더 많은 측면을 덮는다. 반대로 정답 근거가 한 문서에 집중된 질문에서는 다양화가 관련성을 해칠 수 있어 `lambda_mult`를 높인다.
- **한계**: 다양성은 임베딩 유사도로 재므로 임베딩이 구분하지 못하는 중복은 못 걸러낸다. 후보 풀(`fetch_k`)이 이미 한쪽에 치우쳐 있으면 MMR도 소용이 적다. 문서 단위 중복(같은 규정의 다른 버전)은 메타데이터 필터로 따로 처리한다.
- **원리 연결**: 추천 목록 다양화의 [주제 다양화](#topic-diversification)와 같은 발상이다(이미 고른 항목과의 유사도 페널티).

## 그림으로 보기
```mermaid
flowchart LR
    Q["질의"] --> V["벡터 검색 fetch_k=20"]
    V --> M["MMR 그리디 선택"]
    M --> K["k=4 청크"]
    K --> L["LLM 컨텍스트"]
```
```mermaid
flowchart TD
    A["lambda_mult → 1"] --> A1["관련성만: 중복 가능"]
    B["lambda_mult → 0"] --> B1["다양성만: 무관 청크 위험"]
    C["0.5 부근"] --> C1["균형"]
```

## 예시
```python
retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 4, "fetch_k": 20, "lambda_mult": 0.5},
)
docs = retriever.invoke("출장 시 숙박비 한도와 예외 규정은?")
```
(LangChain 문서의 인자 의미에 따른 사용 예. 실제 클래스 이름과 import 경로는 설치 버전에서 확인해야 한다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 유사도 검색 | 가장 가까운 k개, 중복 가능 |
| MMR | 관련성 + 이미 고른 것과의 비유사성 |
| 리랭킹(크로스 인코더) | 질의-문서 관련성을 정밀 재평가 |
| [MMR 알고리즘](#mmr-algorithm) | 이 글의 원리 |

## 더 읽을거리
- [LangChain VectorStore.max_marginal_relevance_search 레퍼런스](https://reference.langchain.com/python/langchain-core/vectorstores/base/VectorStore/max_marginal_relevance_search) — 직접 읽은 인자 설명.
- [Perform Maximal Marginal Relevance search with LangChain on Bigtable](https://docs.cloud.google.com/bigtable/docs/mmr-vector-search) — 검색 결과로만 확인.
