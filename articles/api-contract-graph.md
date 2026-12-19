# 그래프의 입출력 계약

> LangGraph 그래프가 **무엇을 받고(입력) 무엇을 돌려주는지(출력)**를 스키마로 못 박아, 그래프를 부르는 쪽과 만드는 쪽이 내부 구현과 상관없이 약속을 지키게 하는 것이다.

## 쉽게 말하면
식당 주문서와 영수증을 생각해 보자. 손님은 주문서에 메뉴만 쓰고, 영수증에는 가격과 메뉴만 받는다. 주방 안의 조리 메모나 재료 손질 순서는 손님이 몰라도 된다. 주문서·영수증이 입출력 계약이고, 주방 메모는 내부 상태다.

## 자세히
(2026-12-19, LangChain 공식 문서 "Define and update state"의 입력·출력·비공개 스키마 예제를 열어 읽고 정리)
- **세 층**: 내부 공용 상태 `OverallState`(노드끼리 주고받는 칸 전체), 입력 스키마 `input_schema`(`invoke`에 넣는 값을 검증), 출력 스키마 `output_schema`(결과에 나올 필드만 걸러냄).
- **비공개 상태**: 한 노드가 다음 노드에게만 넘기는 값은 `OverallState`에 넣지 않고 노드가 읽고 쓰는 키로만 선언한다. 문서 예제에서 `draft`는 `step_1`에서 `step_2`로 갔지만 최종 결과에는 없다.
- **코드 모양(문서 예제 요약)**
  ```python
  builder = StateGraph(OverallState, input_schema=InputState, output_schema=OutputState)
  ```
  `graph.invoke({"question": "hi"})`는 `{'answer': ...}`만 돌려준다.
- **주의(문서 기재)**: `stream_mode="values"`에서는 비공개 채널도 스트림에 보일 수 있어 제한하려면 `output_keys`를 쓴다. Pydantic 입력 검증은 **첫 노드**에만 적용되고, 이후 노드 사이 값은 검증하지 않는다.
- **팀 협업에서의 가치(제안)**: 계약을 문서화하면 내부 노드를 바꿔도 호출자가 안 깨진다. 계약을 바꿀 때는 필드 추가(호환)와 이름 변경·삭제(비호환)를 구분해 버전을 올린다 → [스키마 진화](#schema-evolution).

## 그림으로 보기
```mermaid
flowchart LR
    I["입력 InputState<br/>question"] --> S1["step_1"]
    S1 -->|"비공개 draft"| S2["step_2"]
    S2 --> O["출력 OutputState<br/>answer"]
```
```mermaid
flowchart TD
    C["호출자 팀"] -->|"입력 계약"| G["그래프"]
    G -->|"출력 계약"| C
    G --> N["내부 노드·비공개 상태<br/>자유롭게 변경 가능"]
```

## 예시
- 고객문의 분류 그래프: 입력 `{문의문}`, 출력 `{분류, 근거}`. 내부의 검색·재시도 상태는 숨긴다.
- 팀 규칙: 출력 필드를 삭제하려면 한 버전 동안 "사용 중단" 표시 후 제거.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 입출력 스키마 | 호출자와의 **외부 약속** |
| 상태(OverallState) | 노드끼리의 **내부 공유 칸** |
| [여러 스키마](#langgraph-multiple-schemas) | 이 글의 상위 개념 |
| [스키마 진화](#schema-evolution) | 약속을 바꾸는 방법 |

## 더 읽을거리
- [LangGraph: Define and update state](https://docs.langchain.com/oss/python/langgraph/graph-api-state.md) — 입력·출력·비공개 스키마 예제.
- [LangGraph Graph API 사용](https://docs.langchain.com/oss/python/langgraph/use-graph-api) — 상태 스키마와 리듀서 개요.
