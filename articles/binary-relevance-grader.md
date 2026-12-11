# 이진 관련성 채점기

> 검색된 문서가 질문과 관련 있는지를 **yes/no 두 값의 구조화 출력**으로 판정하는 채점기. 결과가 단순해 그래프 분기(답변 생성 vs 질문 재작성)를 간단하게 만든다.

## 쉽게 말하면
교통 신호등처럼 "가도 된다/안 된다" 두 가지만 내면 다음 행동이 바로 정해진다. 점수 0.63처럼 애매한 값보다 분기 규칙이 단순해 파이프라인이 안정적이다.

## 자세히
(LangChain LangGraph "Agentic RAG" 튜토리얼 기준)
- **구조**: `grade_documents` 노드에서 채점 모델이 **구조화된 `binary_score`("yes" 또는 "no")**를 반환해 검색 문서가 관련 있는지 확인한다.
- **채점 프롬프트(튜토리얼)**: "문서에 사용자 질문과 관련된 **키워드나 의미**가 있으면 관련 있음으로 채점하라."
- **분기**: 검색 뒤 조건부 간선이 채점 결과로 선택한다 — **yes → `generate_answer`**, **no → `rewrite_question`**(질문을 다시 써서 질의 노드로 되돌려 재검색). 단순한 이진 값이라 라우팅 함수가 짧다.
- **장점**: 분기 단순, 구조화 출력으로 파싱 오류 감소([Pydantic 출력 모델](#pydantic-output-model)), 평가가 쉽다([채점기 평가](#grader-evaluation)), 비용 낮은 모델로도 구현.
- **단점**: 정보 손실 — "약간 관련", "일부만 관련" 같은 정도를 표현하지 못한다. 문서 여러 개를 한 번에 채점하면 일부만 관련인 경우를 뭉뚱그린다. 임계 경계 사례에서 판정이 흔들릴 수 있다.
- **확장**: 3단계(관련/부분/무관)나 0~1 점수로 늘리면 [CRAG](#corrective-rag)처럼 신뢰도에 따라 세 갈래 행동(사용/보완/교체)을 선택할 수 있다([검색 평가기](#retrieval-evaluator)).
- **주의**: 튜토리얼의 프롬프트는 단순한 예시다. 도메인에 맞는 구체적 기준과 예시를 넣고 채점 정확도를 직접 측정한다. 채점 입력의 문서는 데이터로만 취급하게 지시해 프롬프트 인젝션을 방어한다.

## 그림으로 보기
```mermaid
flowchart LR
    D["검색 문서 + 질문"] --> G["채점기: binary_score"]
    G -->|yes| A["generate_answer"]
    G -->|no| R["rewrite_question → 재검색"]
```

## 예시
```python
from pydantic import BaseModel, Field
class GradeDocuments(BaseModel):
    binary_score: str = Field(description="관련 있으면 'yes', 없으면 'no'")
grader = model.with_structured_output(GradeDocuments)
score = grader.invoke(prompt.format(question=q, context=doc)).binary_score
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 이진 채점기 | yes/no, 분기 단순 |
| 점수형 채점기 | 연속 점수, 임계값 필요 |
| 3단계 채점 | 부분 관련까지 표현 |
| [검색 평가기](#retrieval-evaluator) | 문서 전체 신뢰도를 내는 더 넓은 개념 |

## 더 읽을거리
- [LangGraph: Agentic RAG](https://docs.langchain.com/oss/python/langgraph/agentic-rag) — grade_documents와 분기(열어서 읽음)
