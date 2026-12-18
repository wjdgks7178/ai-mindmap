# 메시지 자르기·요약

> 대화가 길어져 모델의 컨텍스트 창을 넘기기 전에 **오래된 메시지를 줄이는 전략**. LangGraph 문서가 드는 방법은 ① **자르기(trim)**: 모델에 보낼 목록만 줄임 ② **삭제**: 상태에서 영구 제거 ③ **요약**: 앞부분을 요약문으로 대체. 어느 쪽이든 정보 손실과 형식 유효성을 챙겨야 한다.

## 쉽게 말하면
**책상 위 서류 정리**다. 오래된 서류를 ① 서랍에는 두고 오늘 쓸 것만 책상에 올려놓거나(자르기) ② 파쇄하거나(삭제) ③ 한 장짜리 요약본으로 바꿔 둔다(요약). 파쇄하면 나중에 필요해도 못 찾고, 요약은 정리하는 수고와 요약이 틀릴 위험이 있다.

## 자세히
(LangGraph 문서 *Add memory*, 직접 읽음)
- **전제**: 체크포인터가 상태를 저장해도 "저장한 것을 모델에 전부 보내는 것은 아니다". **모델을 부르는 노드가 무엇을 보낼지 정한다.** 긴 대화는 컨텍스트 창을 넘을 수 있다.
- **① 자르기**: `langchain_core`의 `trim_messages`로 **모델 입력만** 줄이고 **상태는 그대로** 둔다. 예시 설정은 `strategy="last"`(최근 것 유지), `max_tokens=128`, `start_on="human"`, `end_on=("human","tool")`. 앞 메시지는 모델 입력에서 빠지지만 상태에는 남는다.
- **② 삭제**: 상태에서 **영구 제거**하려면 `RemoveMessage(id=…)`를 반환한다. `add_messages` 리듀서가 있는 키(예: `MessagesState`)가 필요하다. 전부 지우려면 `REMOVE_ALL_MESSAGES`.
- **③ 요약**: 자르기·삭제는 정보를 버린다. 상태에 `summary` 키를 두고 요약 노드가 기존 요약을 **확장**한 뒤 최근 2개를 빼고 나머지를 삭제한다. `langmem`의 `SummarizationNode`·`RunningSummary`로도 구현한다.
- **주의(문서)**: ① 남은 기록이 **공급자 규칙에 유효**해야 한다 — 일부는 첫 메시지가 `user`여야 하고, 대부분 도구 호출이 든 `assistant` 메시지 뒤에는 짝이 되는 `tool` 결과가 와야 한다 ② 정보 손실 ③ 요약은 모델 호출이 한 번 더 들고 요약 품질에 의존한다 ④ `start_on`·`end_on`으로 턴 경계를 맞춘다.

## 그림으로 보기
```mermaid
flowchart TD
    H["긴 대화 기록"] --> T["자르기: 모델 입력만 축소<br/>상태 유지"]
    H --> D["삭제: RemoveMessage로 영구 제거"]
    H --> S["요약: 앞부분을 summary로 대체"]
    S --> D
```
```mermaid
flowchart LR
    M["messages"] --> C{"토큰 한도 초과?"}
    C -- 아니오 --> L["그대로 모델 호출"]
    C -- 예 --> R["요약 노드: summary 갱신 + 오래된 메시지 삭제"]
    R --> L
```

## 예시
```python
from langchain_core.messages.utils import trim_messages, count_tokens_approximately

def call_model(state: MessagesState):
    messages = trim_messages(
        state["messages"], strategy="last",
        token_counter=count_tokens_approximately,
        max_tokens=128, start_on="human", end_on=("human", "tool"))
    return {"messages": [model.invoke(messages)]}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [메시지 ID로 갱신·삭제](#message-ids-update) | 삭제의 기술적 수단(`RemoveMessage`) |
| 장기 메모리 | 대화 밖에 저장해 다음 대화에서 꺼냄. 자르기는 한 스레드 안의 길이 관리 |
| [컨텍스트 창](#context-window) | 한도 자체. 자르기·요약은 그 한도에 맞추는 전략 |

## 더 읽을거리
- [LangGraph: Add memory — Manage short-term memory](https://docs.langchain.com/oss/python/langgraph/add-memory) — trim/delete/summarize 코드와 주의점(직접 읽음).
