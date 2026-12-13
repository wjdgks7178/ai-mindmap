# 같은 super-step의 병렬 노드는 같은 입력을 본다

> LangGraph에서 한 super-step에 함께 도는 병렬 노드들은 **같은 시작 상태를 읽고**, 서로의 결과를 보지 못한다. 그리고 **같은 키에 동시에 값을 쓰면 리듀서가 없는 한 오류**(`InvalidUpdateError`)가 난다.

## 쉽게 말하면
두 사람이 같은 서류 사본을 받아 각자 고친 뒤 한꺼번에 제출하는 상황이다. 서로 상대의 수정은 보지 못하고, 같은 칸을 서로 다르게 고쳤다면 "어느 쪽이 맞냐"를 정하는 규칙(리듀서)이 없으면 접수 창구가 거부한다.

## 자세히
(LangGraph 1.3.3으로 이 루틴이 직접 실행했다. super-step 정의는 공식 문서 "Graph API"를 직접 읽은 내용을 따랐다.)
- **실험 ① 같은 입력**: 그래프 `a(n+1) → (b1, b2 병렬) → 끝`. `b1`은 `seen`에 자기가 본 `n`을 기록하고 `n`을 ×10, `b2`는 자기가 본 `n`만 기록한다. `n=1`로 실행하면 최종 상태는 `{'n': 20, 'seen': [('b1이 본 n', 2), ('b2가 본 n', 2)]}`. **b1이 n을 20으로 바꿨는데도 b2는 2를 봤다.** 병렬 노드는 같은 super-step의 시작 상태를 읽는다.
- **실험 ② 같은 키 동시 쓰기**: `x(n+1) → (y1: n×10, y2: n×100 병렬)`에서 `n`에 리듀서가 없으면 `InvalidUpdateError: At key 'n': Can receive only one value per step. Use an Annotated key to handle multiple values.`로 실패했다. 한 step에 한 키는 한 값만 받을 수 있다는 메시지다.
- **해결(오류 메시지의 안내 + 일반 원칙)**: 병렬로 같은 키에 쓰는 구조라면 키에 **리듀서**를 단다(`Annotated[list, operator.add]`처럼). 실험 ①의 `seen`은 `operator.add`를 단 목록이라 두 노드의 기록이 합쳐졌다. 값을 합치는 방식(더하기·최댓값·목록 이어붙이기)은 직접 정한다. 합칠 필요가 없으면 병렬 노드가 **서로 다른 키**에 쓰게 한다.
- **설계 의미(일반 원칙)**: ① 병렬 노드 사이에 의존이 있으면 병렬로 두지 말고 순차로 만든다 ② 병렬 결과를 합치는 "수집" 노드를 뒤에 둔다 ③ 합치는 순서가 결과에 영향을 주는 리듀서는 피한다.

## 그림으로 보기
```mermaid
flowchart TD
  A["a: n=2"] --> B1["b1: n을 2로 봄 → n=20"]
  A --> B2["b2: n을 2로 봄(20이 아님)"]
  B1 --> M["리듀서로 합침"]
  B2 --> M
```
```mermaid
flowchart LR
  W1["y1이 n 쓰기"] --> X{"키 n에 리듀서?"}
  W2["y2가 n 쓰기"] --> X
  X -- 없음 --> E["InvalidUpdateError"]
  X -- 있음 --> OK["합쳐서 반영"]
```

## 예시
```python
class S(TypedDict):
    n: int
    seen: Annotated[list, operator.add]   # 병렬 노드의 기록을 합침
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 순차 노드 | 앞 노드의 결과를 읽음 |
| 병렬 노드(같은 super-step) | 같은 시작 상태를 읽음 |
| 리듀서 | 같은 키에 온 여러 값을 합치는 규칙 |
| [Pregel super-step](#pregel-super-step) | 병렬 노드를 묶는 라운드 |

## 더 읽을거리
- [Graph API — LangGraph 문서](https://docs.langchain.com/oss/python/langgraph/graph-api) — 병렬 노드와 super-step(직접 읽음)
