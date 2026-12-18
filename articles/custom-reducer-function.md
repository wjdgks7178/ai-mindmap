# 사용자 정의 리듀서

> LangGraph에서 **두 값(현재 값 `left`, 노드가 낸 업데이트 `right`)을 받아 합친 새 값을 돌려주는 함수**를 직접 만들어 상태 키에 붙이는 것. `Annotated[타입, 함수]`로 키에 연결하면, 그 키를 갱신할 때마다 이 함수로 합쳐진다.

## 쉽게 말하면
**회의록 취합 규칙**이다. 기본 규칙은 "새 글이 오면 옛 글을 지우고 교체"(덮어쓰기)다. 하지만 "새 글을 옛 글 뒤에 붙여라", "점수는 큰 쪽만 남겨라"처럼 상황에 맞는 규칙이 필요할 때, 그 규칙을 함수로 써서 건네는 것이 사용자 정의 리듀서다.

## 자세히
(LangGraph 문서 *Graph API*, 직접 읽음)
- **호출 방식**: `new_value = reducer(left=현재값, right=노드_업데이트)`. 반환값이 새 상태 값이 된다.
- **예**: 문자열 리스트를 이어 붙이는 리듀서
  ```python
  def append_strings(left: list[str], right: list[str]) -> list[str]:
      return left + right

  class State(TypedDict):
      tags: Annotated[list[str], append_strings]
  ```
- **기본 동작**: 리듀서가 없는 키는 업데이트로 **덮어쓴다**. 노드는 부분 업데이트를 반환하므로 반환하지 않은 키는 이전 값을 유지한다.
- **내장 선택지**: `operator.add`는 리스트를 이어 붙인다(`bar: Annotated[list[str], operator.add]` → `bar`는 누적, `foo`는 덮어쓰기). 대화 기록에는 `add_messages`를 쓴다 — 추가하면서 **같은 ID의 기존 메시지는 제자리 갱신**한다. 문서는 `operator.add`가 추가만 해서 사람 개입(HITL) 편집 때 기존 메시지를 제자리에서 고치지 못한다고 설명한다.
- **설계 요령(해석)**: ① 병렬 노드가 같은 키를 쓸 가능성이 있으면 **순서와 무관한(교환 가능한)** 리듀서가 안전하다([교환 법칙](#commutative-reducers)) ② 합쳐도 길이가 무한히 커지지 않게 자르거나 요약한다 ③ 입력 두 값의 타입이 항상 일치하게 노드 반환 형식을 지킨다.

## 그림으로 보기
```mermaid
flowchart LR
    L["현재 값 left"] --> R["리듀서 함수"]
    U["노드 업데이트 right"] --> R
    R --> N["새 상태 값"]
```
```mermaid
flowchart TD
    K["상태 키"] --> Q{"리듀서 지정?"}
    Q -- 없음 --> O["덮어쓰기"]
    Q -- operator.add --> A["리스트 이어 붙이기"]
    Q -- add_messages --> M["추가 + ID로 갱신"]
    Q -- 사용자 함수 --> C["내가 정한 규칙"]
```

## 예시
```python
def keep_max(left: int, right: int) -> int:
    return max(left, right)

class State(TypedDict):
    best_score: Annotated[int, keep_max]   # 병렬 노드 여러 개가 점수를 내도 최댓값만 남김
```
`max`는 순서가 바뀌어도 결과가 같아 병렬 실행에 안전하다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [리듀서](#langgraph-reducer) | 개념 전체. 사용자 정의는 그 구현을 내가 쓰는 경우 |
| [부분 상태 갱신](#partial-state-update) | 어떤 키를 바꿀지. 리듀서는 어떻게 합칠지 |
| `add_messages` | 메시지 전용 내장 리듀서 |

## 더 읽을거리
- [LangGraph: Graph API — Reducers](https://docs.langchain.com/oss/python/langgraph/graph-api) — `left`/`right` 호출 방식과 예(직접 읽음).
