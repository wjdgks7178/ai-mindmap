# GraphRAG 질의 모드 4종

> Microsoft GraphRAG는 질문 유형에 따라 **Local·Global·DRIFT·Basic** 네 가지 질의 방식을 둔다. 특정 개체와 그 이웃을 보는 Local, 전체를 요약하는 Global, 둘을 섞는 DRIFT, 일반 벡터 검색인 Basic이다.

## 쉽게 말하면
도서관 사서가 질문에 따라 다르게 일한다. "이 인물이 누구야?"는 인물 카드와 주변 인물을 찾고(Local), "이 도서관의 큰 흐름은?"은 서가별 요약을 모아 답하고(Global), 둘이 섞인 질문은 인물 탐색에 요약을 곁들이며(DRIFT), 단순한 사실은 그냥 비슷한 쪽지를 찾는다(Basic).

## 자세히
(2026-12-19, Microsoft GraphRAG 공식 문서의 첫 페이지·Local Search·Global Search 페이지를 열어 확인. DRIFT의 세부 동작은 읽지 못함)
- **Local**: 질의(그리고 선택적으로 대화 이력)를 **개체 설명 임베딩**과 매칭해 진입점 개체를 찾는다. 거기서 텍스트 단위, 커뮤니티 보고서, 연결된 개체와 관계, 공변량을 모아 순위를 매기고 **정해진 크기의 컨텍스트 창**에 담아 답을 만든다. 문서의 예는 "카모마일의 치유 특성은?" 같은 **특정 개체와 그 연결**에 대한 질문.
- **Global**: 커뮤니티 보고서를 **맵-리듀스**로 요약해 데이터셋 **전체** 질문에 답한다. 어느 계층 수준을 쓰는지가 철저함과 비용을 가른다([커뮤니티 수준 선택](#community-level-choice)).
- **DRIFT**: 문서 첫 페이지의 한 줄 설명으로는 "**로컬 개체 탐색과 커뮤니티 맥락을 결합**"한다.
- **Basic**: **표준 top-k 벡터 검색** — 기본 RAG로 충분한 질문용.
- **선택 지침(제안)**: ① 구체 사실 한 곳 → Basic ② 특정 개체·관계 → Local ③ 전체 주제·흐름 → Global ④ 둘이 섞임 → DRIFT. 비용은 Basic < Local < Global 순으로 커지는 경향이 있다(Global의 낮은 수준은 특히 비쌈, 문서 설명).
- **그래프 시스템도 벡터 검색을 포함**한다는 점이 중요하다. 그래프 대 벡터가 양자택일이 아니다([그래프 vs 벡터 검색](#graph-vs-vector-retrieval)).

## 그림으로 보기
```mermaid
flowchart TD
    Q{"질문 유형"}
    Q -->|"한 군데 사실"| B["Basic: 벡터 top-k"]
    Q -->|"특정 개체와 이웃"| L["Local: 개체에서 주변으로 확장"]
    Q -->|"전체 주제·흐름"| G["Global: 커뮤니티 보고서 맵-리듀스"]
    Q -->|"개체 + 큰 맥락"| D["DRIFT: Local + 커뮤니티 맥락"]
```
```mermaid
flowchart LR
    LQ["Local 질의"] --> E["개체 임베딩 매칭"] --> N["이웃·텍스트·보고서 수집"] --> C["컨텍스트 창에 맞춤"] --> A["답"]
```

## 예시
- Basic: "휴가 신청 마감일은?" / Local: "A 프로젝트의 담당 팀과 의존 시스템은?" / Global: "올해 불만의 큰 주제는?"
- 교육 포인트: 질문 6개를 주고 네 모드 중 맞는 것을 고르는 분류 활동.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Local | 특정 개체 중심 확장 |
| Global | 전체 요약(맵-리듀스) |
| DRIFT | 로컬 탐색 + 커뮤니티 맥락 |
| Basic | 일반 벡터 검색 |
| [GraphRAG 로컬 vs 글로벌](#graphrag-local-vs-global) | 두 모드 비교 노드 |

## 더 읽을거리
- [Microsoft GraphRAG 문서](https://microsoft.github.io/graphrag/) — 네 모드의 개요.
- [Local Search](https://microsoft.github.io/graphrag/query/local_search/) — 개체 진입점과 이웃 확장.
- [Global Search](https://microsoft.github.io/graphrag/query/global_search/) — 맵-리듀스와 수준.
