# InvalidUpdateError 읽기

> `InvalidUpdateError: At key 'n': Can receive only one value per step.`는 **한 super-step에서 병렬 노드 둘 이상이 같은 상태 키에 쓰는데 합치는 규칙(리듀서)이 없을 때** 나는 LangGraph 오류다. 해결은 **리듀서를 달거나 서로 다른 키에 쓰게** 하는 것이다.

## 쉽게 말하면
두 사람이 같은 칸에 동시에 다른 값을 적으면 접수 창구는 "어느 값을 받아야 하나요?"라며 거부한다. 합산할지 한쪽을 고를지 규칙을 주거나, 두 사람이 다른 칸에 적게 하면 된다.

## 자세히
(LangGraph 1.3.3으로 이 루틴이 직접 실행했다. super-step 정의는 공식 문서 "Graph API"를 직접 읽은 내용을 따랐다.)
- **재현(직접 실행)**: `x`(n=1) 다음에 `y1`(n=10)과 `y2`(n=20)가 **병렬**로 같은 키 `n`에 쓰는 그래프를 리듀서 없이 실행했다. 오류 전문:
  `InvalidUpdateError — At key 'n': Can receive only one value per step. Use an Annotated key to handle multiple values.` 그리고 문제 해결 안내 링크(`.../errors/INVALID_CONCURRENT_GRAPH_UPDATE`)가 함께 나왔다.
- **읽는 법**: ① **어느 키**(`n`)가 문제인지 ② "한 step에 한 값만"이라는 규칙 ③ 해결 힌트("Annotated 키 사용"). 오류 코드 이름 `INVALID_CONCURRENT_GRAPH_UPDATE`는 **동시(concurrent) 업데이트**가 원인이라는 뜻이다.
- **해결 ① 리듀서(직접 실행)**: `n: Annotated[int, operator.add]`로 바꾸면 같은 그래프가 `n = 0 + 1 + 10 + 20 = 31`로 성공했다.
- **해결 ② 키 분리(직접 실행)**: `y1`은 `a`에, `y2`는 `b`에 쓰도록 바꾸면 `{'n': 1, 'a': 10, 'b': 20}`로 성공했다. 합칠 필요가 없을 때는 이 방법이 가장 단순하다.
- **고르는 법(일반 원칙)**: 값을 **합쳐야** 하면 리듀서([리듀서 고르기](#state-reducer-choice)), 각자 독립 결과면 **키를 분리**하고 수집 노드에서 합친다. 병렬이 아니라 **순차**로 둬도 되는지도 확인한다(순차면 이 오류는 나지 않는다).

## 그림으로 보기
```mermaid
flowchart TD
  X["x"] --> Y1["y1: n=10"]
  X --> Y2["y2: n=20"]
  Y1 --> E{"키 n에 리듀서?"}
  Y2 --> E
  E -- 없음 --> ERR["InvalidUpdateError"]
  E -- 있음 --> OK["합쳐서 반영"]
```
```mermaid
flowchart LR
  F1["해결 1: 리듀서 add → n=31"]
  F2["해결 2: 키 분리 → a=10, b=20"]
```

## 예시
```python
class S(TypedDict):
    n: Annotated[int, operator.add]   # 해결 1
# 또는
class S(TypedDict):
    a: int; b: int                    # 해결 2
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| InvalidUpdateError | 병렬 동시 쓰기에 규칙이 없어 거부 |
| 리듀서 | 합치는 규칙을 제공해 해결 |
| 키 분리 | 충돌 자체를 없앰 |
| [병렬 노드 상태](#parallel-nodes-same-state) | 이 오류를 처음 보여 준 글 |

## 더 읽을거리
- [Graph API — LangGraph 문서](https://docs.langchain.com/oss/python/langgraph/graph-api) — super-step과 병렬 노드(직접 읽음)
