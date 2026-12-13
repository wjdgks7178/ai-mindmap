# 서브그래프 병렬 호출과 네임스페이스

> `Send`로 같은 노드를 여러 입력으로 **병렬 호출**하면(팬아웃), LangGraph는 한 super-step 안에 **같은 이름의 작업(task) 여러 개**를 만든다. 이름이 같아도 각 작업은 **고유한 id와 경로**를 가져 구분된다. 서브그래프를 병렬로 부를 때 상태를 따로 추적하려면 이 구분이 필요하다.

## 쉽게 말하면
같은 업무를 세 사람에게 나눠 맡기면 업무명은 모두 "견적 작성"이지만 담당자별 접수번호는 다 다르다. 결과를 모을 때도, 문제가 생겼을 때 추적할 때도 접수번호로 구분한다.

## 자세히
(LangGraph 1.3.3, `InMemorySaver`로 이 루틴이 직접 실행했다. super-step 정의는 공식 문서 "Graph API"를 직접 읽은 내용을 따랐다. 실험에서는 서브그래프를 노드 함수 안에서 `invoke`로 호출했다.)
- **실험 그래프**: 부모 상태 `{items, out(리듀서 operator.add)}`. 시작 조건부 간선에서 `items`의 각 원소마다 `Send("sub", {"item": i, ...})`를 반환해 `sub` 노드를 3번 병렬 호출한다. `sub` 노드는 내부에서 서브그래프(`work`: `item×10`)를 호출한다.
- **직접 확인한 결과**
  1. `items=[1,2,3]` → 최종 `out=[10,20,30]`.
  2. 부모 체크포인트가 **3개**(`__start__` 직전, `('sub','sub','sub')` 대기, 종료)였다. 즉 팬아웃된 3개가 **하나의 super-step**에 들어 있다.
  3. 그 시점의 `tasks`는 이름이 모두 `sub`인 작업 3개였고 **id가 모두 달랐으며**(앞 8자리 `5d723596`, `d9e2bec3`, `7a8f79a1`) `path`는 `('__pregel_push', 0, False)`, `(…, 1, …)`, `(…, 2, …)`로 **푸시 순번**이 달랐다.
- **의미**: 같은 노드 이름의 병렬 작업은 **이름이 아니라 task id·경로로 구분**한다. 서브그래프 상태를 병렬 호출별로 추적하거나 디버깅할 때 이 id를 쓴다(해석). 서브그래프를 별도 그래프 노드로 붙여 쓰는 경우의 네임스페이스(`checkpoint_ns`) 구성은 이 실험에서 확인하지 못했다.
- **주의(일반 원칙)**: ① 병렬 결과를 합칠 키에는 리듀서가 필요하다([병렬 노드 상태](#parallel-nodes-same-state)) ② 팬아웃 개수가 많으면 한 super-step에서 동시에 실행되는 작업이 늘어 외부 API 호출이 몰릴 수 있다(동시성 한도 확인) ③ 한 작업이 실패하면 재시도 단위가 어떻게 되는지 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
  S["super-step 0: 팬아웃(Send ×3)"] --> T1["sub (id 5d72…) item=1"]
  S --> T2["sub (id d9e2…) item=2"]
  S --> T3["sub (id 7a8f…) item=3"]
  T1 --> R["리듀서: out 합치기"]
  T2 --> R
  T3 --> R
```
```mermaid
flowchart LR
  N["같은 이름 sub ×3"] --> I["task id·path 푸시 순번으로 구분"]
```

## 예시
```python
def fan(s):
    return [Send("sub", {"item": i, "out": []}) for i in s["items"]]
g.add_conditional_edges(START, fan, ["sub"])
st = app.get_state(mid.config)
[(t.name, t.id[:8], t.path) for t in st.tasks]
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 순차 호출 | 서브그래프를 하나씩 차례로 |
| 병렬 호출(Send) | 한 super-step에 여러 작업 |
| task id | 같은 이름의 병렬 작업을 구분하는 식별자 |
| [Pregel super-step](#pregel-super-step) | 병렬 작업을 묶는 라운드 |

## 더 읽을거리
- [Graph API — LangGraph 문서](https://docs.langchain.com/oss/python/langgraph/graph-api) — super-step과 병렬 노드(직접 읽음)
