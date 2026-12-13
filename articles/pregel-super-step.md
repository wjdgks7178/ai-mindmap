# Pregel super-step 모델

> LangGraph는 그래프를 **Google Pregel 방식의 메시지 전달**로 실행한다. 실행은 "super-step"이라는 라운드로 나뉘며, **병렬로 도는 노드는 한 super-step을 공유하고 순차 노드는 각자 super-step을 가진다.** 체크포인트·재귀 한도·병렬 처리가 모두 이 단위로 움직인다.

## 쉽게 말하면
릴레이 경기에서 "라운드 1: 1번 주자, 라운드 2: 두 명의 주자가 동시에, 라운드 3: 마지막 주자"처럼 한 라운드에 뛰는 사람들이 한 묶음이다. 라운드가 끝나야 다음 라운드가 시작되고, 모든 라운드에 뛸 사람이 없으면 경기는 끝난다.

## 자세히
(LangGraph 공식 문서 "Graph API"를 직접 읽었고, 아래는 LangGraph 1.3.3으로 이 루틴이 직접 실행한 결과다.)
- **문서의 설명**: 병렬 노드는 같은 super-step에서 실행되고, 순차 노드는 별도의 super-step을 쓴다. 노드는 **들어오는 간선으로 입력을 받으면 활성화**되고, 대기 중인 메시지가 없으면 비활성이 된다. **모든 노드가 비활성이고 전송 중인 메시지가 없으면 실행이 끝난다.**
- **재귀 한도(문서)**: 한 번의 실행에서 가능한 **super-step 수의 상한**이며 초과하면 `GraphRecursionError`가 난다. 기본값은 버전 1.1.4부터 **10,007**, 1.0.6~1.1.3은 10,000이다. `recursion_limit`을 설정(`configurable` 안이 아니라 최상위 키)하거나 환경 변수로 바꾼다.
- **직접 만든 그래프**: `a → (b1, b2 병렬) → c → d`. `stream(..., stream_mode="updates")`로 보면 업데이트가 노드마다 따로 나왔다(`a`, `b1`, `b2`, `c`, `d` 순). 하지만 체크포인트 이력의 메타데이터를 보면 단계(step)는 다음과 같았다.

| step | source | 다음에 실행될 노드(`next`) |
|---|---|---|
| −1 | input | `('__start__',)` |
| 0 | loop | `('a',)` |
| 1 | loop | **`('b1', 'b2')`** |
| 2 | loop | `('c',)` |
| 3 | loop | `('d',)` |
| 4 | loop | `()` (종료) |

  `b1`과 `b2`는 **같은 super-step(1)에 함께** 들어 있다. 스트림의 `updates`가 노드별로 나뉘어 보이는 것과 super-step 경계는 다르다는 점에 유의한다. 이 실험의 최종 상태는 `log=['a','b1','b2','c','d']`(리듀서 `operator.add`로 병렬 결과를 합침).
- **의미(일반 원칙)**: ① **체크포인트는 super-step 경계마다** 저장된다(위 이력과 일치) ② 같은 super-step의 병렬 노드는 서로의 결과를 보지 못하고 같은 입력 상태를 본다(해석) ③ 병렬 노드가 같은 키를 쓰면 **리듀서**가 필요하다 ④ 재귀 한도는 노드 수가 아니라 super-step 수 기준이므로 반복 루프가 길면 한도를 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["super-step 0: a"] --> B["super-step 1: b1 · b2 (병렬)"] --> C["super-step 2: c"] --> D["super-step 3: d"]
```
```mermaid
flowchart TD
  S["super-step 끝"] --> CP["체크포인트 저장"]
  CP --> N{"활성 노드 있음?"}
  N -- 예 --> NX["다음 super-step"]
  N -- 아니오 --> END["실행 종료"]
```

## 예시
```python
for h in app.get_state_history(cfg):
    print(h.metadata["step"], h.next)   # super-step 번호와 다음 노드
app.invoke(inp, {"recursion_limit": 50})   # super-step 상한
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| super-step | 한 라운드(병렬 노드를 묶음) |
| 노드 | 라운드 안에서 실행되는 작업 단위 |
| [체크포인트](#langgraph-checkpoint) | super-step 경계에서 저장되는 상태 |
| 재귀 한도 | 실행할 수 있는 super-step 수의 상한 |

## 더 읽을거리
- [Graph API — LangGraph 문서](https://docs.langchain.com/oss/python/langgraph/graph-api) — super-step·재귀 한도(직접 읽음)
