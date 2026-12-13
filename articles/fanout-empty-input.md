# 팬아웃 입력이 0개일 때

> `Send` 팬아웃에서 입력 목록이 **비어 있으면 작업이 하나도 만들어지지 않아**, 그 뒤의 수집 노드가 **실행되지 않고** 그래프가 조용히 끝난다. 직접 돌려 보니 `summary`가 빈 문자열인 채 오류 없이 종료됐다.

## 쉽게 말하면
시험지가 0장이면 채점자에게 나눠 줄 것이 없어 채점도, 점수 집계도 시작되지 않는다. 집계 담당자가 "0건 처리"라고 보고하길 기대했다면 보고서가 비어 버린다. 빈 경우를 따로 안내해야 한다.

## 자세히
(LangGraph 1.3.3으로 이 루틴이 직접 실행했다. super-step과 노드 활성화는 공식 문서 "Graph API"를 직접 읽은 내용을 따랐다: 노드는 들어오는 메시지가 있어야 활성화된다.)
- **실험 그래프**: `START →(조건부 간선 fan)→ work(Send) → collect → END`. `collect`는 `summary="N건 처리"`를 쓴다.
- **결과(직접 실행)**

| 입력 `items` | 결과 |
|---|---|
| `[1, 2, 3]` | `out=[10,20,30]`, `summary='3건 처리'` |
| `[]` | `out=[]`, **`summary=''`**(오류 없음, `collect` 미실행) |

  빈 입력에서는 `work` 작업이 없고 따라서 `collect`로 가는 메시지도 없어 **수집 노드가 실행되지 않았다.** 예외도 나지 않아 호출자가 눈치채기 어렵다. 이는 노드가 입력 메시지가 있어야 활성화된다는 문서 설명과 일치한다.
- **보완(직접 실행)**: 팬아웃 함수가 빈 목록이면 **`collect`로 직접 `Send`** 하도록 바꿨다(`[...] or [Send("collect", s)]`). 조건부 간선의 도착지에 `work`와 `collect`를 모두 선언하고 실행하자 빈 입력에서도 `summary='0건 처리'`가 나왔다.
- **쓰는 법(일반 원칙)**: ① 팬아웃 앞에서 빈 입력을 **시나리오 테스트**에 넣는다 ② 빈 경우의 의도를 정한다 — 오류로 알릴지, "0건"을 정상 결과로 낼지 ③ 결과를 다루는 호출자는 `summary` 같은 필드의 **빈 값**을 구분해 처리한다.

## 그림으로 보기
```mermaid
flowchart TD
  F{"items 비었나?"} -- 아니오 --> W["work ×N → collect"]
  F -- 예(기본) --> X["작업 0개 → collect 미실행 → 조용한 종료"]
  F -- 예(보완) --> C["collect로 직접 Send → 0건 처리"]
```
```mermaid
flowchart LR
  N["메시지 없음"] --> I["노드 비활성"] --> E["실행 종료"]
```

## 예시
```python
def fan(s):
    return [Send("work", {"item": i}) for i in s["items"]] or [Send("collect", s)]
g.add_conditional_edges(START, fan, ["work", "collect"])
```
- 점검: 테스트 입력에 `[]`를 반드시 포함한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 빈 입력(작업 0개) | 수집 노드가 실행되지 않음 |
| 작업 실패 | 오류로 알려짐 |
| [Send 팬아웃 패턴](#send-fanout-pattern) | 팬아웃 기본 구조 |
| [Pregel super-step](#pregel-super-step) | 노드 활성화 규칙의 배경 |

## 더 읽을거리
- [Graph API — LangGraph 문서](https://docs.langchain.com/oss/python/langgraph/graph-api) — 노드 활성화와 종료 조건(직접 읽음)
