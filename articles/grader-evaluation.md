# 채점기 자체 평가

> RAG·에이전트 파이프라인에서 쓰는 **문서·답변 채점기(LLM 판정기)가 얼마나 정확한지**를 정답 라벨이 있는 데이터로 직접 재는 일. 채점기가 틀리면 파이프라인 전체가 잘못 분기하기 때문이다.

## 쉽게 말하면
시험 채점 조교도 채점 실력을 검증해야 한다. 교수가 먼저 채점한 답안 100장을 조교에게 다시 채점시켜 몇 장이 일치하는지 보면 조교를 믿어도 되는지 알 수 있다.

## 자세히
(Anthropic "Define success criteria" 문서와 LangGraph 에이전트형 RAG 튜토리얼 기준 + 일반 평가 절차)
- **왜 필요한가**: LangGraph 튜토리얼의 `grade_documents`는 구조화된 `binary_score`(yes/no)로 문서 관련성을 판정하고 "no"면 질문을 재작성한다. 채점기가 관련 문서를 "no"로 틀리면 불필요한 재작성·재검색이 생기고, 무관한 문서를 "yes"로 틀리면 잘못된 근거로 답을 만든다.
- **Anthropic 문서의 권고**: LLM으로 채점할 때는 **출력을 만든 모델과 다른 모델**로 채점하라고 한다. 평가는 **자동화**하고 **질보다 양**(자동 채점 문제를 많이)을 우선하며, 과제 특화·엣지 케이스 포함으로 설계하라고 한다.
- **절차(제안)**:
  1. **정답 라벨 만들기**: 질문-문서 쌍(또는 질문-답-근거 쌍) 100~수백 건을 사람이 yes/no로 라벨. 엣지 케이스(부분 관련, 모호, 긴 문서) 포함
  2. **채점기 실행**: 같은 쌍을 채점기에 넣어 예측 수집
  3. **지표 계산**: 정확도, **정밀도·재현율**, F1, 혼동 행렬. 어떤 오류가 더 비싼지(무관 문서 통과 vs 관련 문서 탈락)에 따라 임계값·프롬프트를 조정
  4. **오류 분석**: 틀린 사례를 읽고 프롬프트의 기준 문장("관련 키워드나 의미가 있으면 관련")을 구체화
  5. **일관성**: 같은 입력을 반복 채점해 결과가 흔들리는지(온도 낮추기)
  6. **회귀 테스트**: 프롬프트·모델을 바꿀 때마다 같은 평가셋으로 재측정
- **분리 평가**: 채점기의 정확도와 전체 시스템 정확도를 따로 본다. 채점기가 좋아도 검색·생성이 약하면 전체는 낮다.
- **주의**: 라벨 자체의 사람 간 불일치가 있을 수 있어 일치도를 확인한다. 평가셋과 학습/프롬프트 튜닝용 데이터를 분리한다.

## 그림으로 보기
```mermaid
flowchart LR
    L["사람이 라벨한 평가셋"] --> G["채점기 실행"]
    G --> M["정밀도·재현율·F1<br/>혼동 행렬"]
    M --> A["오류 분석 → 프롬프트 수정"]
    A --> G
```

## 예시
```python
tp = sum(1 for y,p in zip(gold,pred) if y=="yes" and p=="yes")
fp = sum(1 for y,p in zip(gold,pred) if y=="no" and p=="yes")
fn = sum(1 for y,p in zip(gold,pred) if y=="yes" and p=="no")
precision = tp/(tp+fp); recall = tp/(tp+fn)
```
관련 문서를 놓치는 것(fn)이 더 비싸면 채점 기준을 느슨하게 조정해 재현율을 올린다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 채점기 평가 | 판정기 자체의 정확도 측정 |
| 파이프라인 평가 | 전체 답변의 품질 측정 |
| [성공 기준](#success-criteria-before-prompting) | 평가 전에 정할 목표 |
| [검색 평가기](#retrieval-evaluator) | 평가 대상이 되는 구성요소 |

## 더 읽을거리
- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/define-success) — LLM 채점·평가 원칙(열어서 읽음)
- [LangGraph: Agentic RAG](https://docs.langchain.com/oss/python/langgraph/agentic-rag) — 문서 채점 노드(열어서 읽음)
