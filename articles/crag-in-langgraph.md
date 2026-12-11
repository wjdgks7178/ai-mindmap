# LangGraph로 구현하는 CRAG

> 문서 **채점 → 분기 → 질문 재작성/보완** 흐름을 LangGraph의 노드와 조건부 간선으로 그려, CRAG식 교정형 RAG를 구현하는 패턴.

## 쉽게 말하면
조사 업무를 흐름도로 그려 두고 "자료가 쓸 만하면 답하고, 아니면 질문을 다시 쓰거나 다른 곳을 찾아본다"는 규칙을 길 표지판(간선)으로 만든 것이다. 에이전트는 표지판을 따라 알아서 돈다.

## 자세히
(LangChain 공식 "Agentic RAG" 튜토리얼 기준; CRAG 논문의 개념과 연결한 구현 정리)
- **튜토리얼 구성**: 블로그 글 세 편을 `requests`·`BeautifulSoup`으로 가져와 tiktoken 기반 분할기로 청크화하고, 인메모리 벡터 저장소(OpenAI 임베딩)에 색인한다. 검색기는 `retrieve_blog_posts` 도구로 감싼다.
- **노드**:
  - `generate_query_or_respond`: 대화를 보고 **직접 답하거나 검색 도구를 호출**한다(필요할 때만 검색 — [적응형 검색](#adaptive-retrieval)).
  - `retrieve`: 검색 도구를 실행하는 `ToolNode`.
  - `grade_documents`: 채점 모델이 구조화된 `binary_score`("yes"/"no")로 **검색 문서의 관련성**을 판정([검색 평가기](#retrieval-evaluator)에 해당하는 역할).
  - `rewrite_question`: 문서가 무관하면 **질문을 다시 써서** 질의 노드로 돌려보낸다.
  - `generate_answer`: 문서가 관련 있으면 검색된 맥락으로 간결한 답을 만든다.
- **간선**: 질의 노드 뒤 조건부 간선 — 도구 호출 요청이 있으면 검색, 없으면 종료. 검색 뒤 조건부 간선 — 채점 결과로 **답변 생성 vs 질문 재작성**을 선택. 재작성 노드는 질의 노드로 **되돌아가** 재검색한다(루프). 튜토리얼은 `tools_condition` 대신 **사용자 정의 라우팅 함수**를 쓴다.
- **CRAG와의 대응**: 평가기=`grade_documents`, 교정 행동=`rewrite_question`(그리고 웹 검색 노드를 추가하면 CRAG의 웹 보완), 정제=문서 필터링 노드([분해-재조합](#decompose-recompose)). 튜토리얼 자체는 CRAG라고 명시하지 않은 에이전트형 RAG 예제다.
- **루프 안전장치**: 재작성 루프는 무한 반복 위험이 있으므로 재귀 한도와 `RemainingSteps`로 종료 경로를 둔다([RemainingSteps](#langgraph-remaining-steps), [GraphRecursionError](#graph-recursion-error-handling)).
- **디버깅**: 튜토리얼은 LangSmith 트레이싱으로 각 단계를 점검하라고 권한다.

## 그림으로 보기
```mermaid
flowchart TB
    S(["시작"]) --> Q["generate_query_or_respond"]
    Q -->|도구 호출 없음| E(["종료: 직접 답"])
    Q -->|검색 요청| R["retrieve"]
    R --> G["grade_documents<br/>binary_score"]
    G -->|yes| A["generate_answer"] --> E
    G -->|no| W["rewrite_question"] --> Q
```

## 예시
```python
def route_after_retrieve(state) -> Literal["generate_answer", "rewrite_question"]:
    return "generate_answer" if grade(state) == "yes" else "rewrite_question"
builder.add_conditional_edges("retrieve", route_after_retrieve)
builder.add_edge("rewrite_question", "generate_query_or_respond")
```
(개념 코드 — 튜토리얼의 실제 함수 구성은 문서 참조.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 고정 RAG | 검색→생성을 항상 한 번 |
| 에이전트형 RAG | 모델이 검색 여부를 결정, 재시도 루프 |
| CRAG | 검색 평가기+교정 행동 틀 |
| [정적 vs 동적 라우팅](#static-vs-dynamic-routing) | 조건부 간선 설계 원칙 |

## 더 읽을거리
- [LangGraph: Agentic RAG](https://docs.langchain.com/oss/python/langgraph/agentic-rag) — 노드·간선 구성(열어서 읽음)
- [Corrective RAG (arXiv 2401.15884)](https://arxiv.org/abs/2401.15884) — 개념(초록)
