# what-if 디버깅 (타임 트래블)

> 에이전트 실행의 **과거 체크포인트로 돌아가 상태 값을 바꾸고 그 지점부터 다시 돌려**, 원래 결과와 비교하는 디버깅 기법이다. LangGraph에서는 replay(재생)와 fork(분기) 두 가지로 한다.

## 쉽게 말하면
게임의 "세이브 파일 불러오기"다. 보스전에서 졌다면 직전 저장 지점으로 돌아가 다른 무기를 들고 다시 도전한다. 원래 플레이 기록은 그대로 남고, 새 시도가 옆 갈래로 생긴다.

## 자세히
(출처: LangGraph 공식 문서 time travel, 2026-12-03 확인. API는 버전에 따라 다르다.)
- **전제**: 체크포인터가 단계마다 상태를 저장해야 한다. `graph.get_state_history(config)`가 체크포인트를 최신순으로 돌려주고, 각 항목의 `next`(다음에 돌 노드)와 `config`(되돌아갈 주소)를 쓴다.
- **replay**: `graph.invoke(None, 체크포인트.config)`. 체크포인트 **이전 노드는 다시 실행하지 않고** 저장된 결과를 쓴다. **이후 노드는 다시 실행**하므로 LLM 호출·API 호출·interrupt 결과가 달라질 수 있다. 마지막 체크포인트(다음 노드 없음)에서 재생하면 아무 일도 안 한다.
- **fork**: `fork = graph.update_state(체크포인트.config, values={"topic": "chickens"})` 후 `graph.invoke(None, fork)`. 롤백이 아니라 **새 분기**를 만들고 원래 이력은 보존된다.
- **`as_node`**: 업데이트를 "특정 노드가 낸 값"으로 취급해 그 노드의 다음 노드부터 이어 가게 한다(노드 건너뛰기, 병렬 분기에 유용).
- **interrupt**: 시간 여행 중에도 다시 걸린다. 두 interrupt 사이를 포크하면 앞 답은 유지하고 뒤 답만 바꿀 수 있다.
- **서브그래프**: 기본(부모 체크포인터 상속)이면 서브그래프 전체가 부모의 한 단계라서 서브그래프 *앞*에서만 되돌릴 수 있고 처음부터 다시 돈다.
- 주의: 되돌려 재실행하면 외부 부작용(메일 발송, 결제)이 **다시 일어날 수 있다**.

## 그림으로 보기
```mermaid
flowchart LR
  A["생성: topic"] --> B["write_joke"]
  B --> C["끝"]
  A -. "체크포인트" .-> F["fork: topic을 chickens로 수정"]
  F --> B2["write_joke 재실행"]
  B2 --> C2["새 결과"]
```
```mermaid
sequenceDiagram
  participant 개발자
  participant 그래프
  개발자->>그래프: get_state_history
  그래프-->>개발자: 체크포인트 목록
  개발자->>그래프: update_state로 값 수정
  개발자->>그래프: invoke None 분기 config
  그래프-->>개발자: 이후 노드만 재실행
```

## 예시
- 요약 에이전트가 잘못된 검색어를 만든 단계로 돌아가 검색어만 고쳐 이후 노드를 재실행, 최종 요약을 원본과 비교.
- 코드: `before=[s for s in graph.get_state_history(cfg) if s.next==("write_joke",)][0]` 후 `graph.update_state(before.config, values={...})`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| replay | 같은 상태로 이후 노드를 다시 실행(결과는 달라질 수 있음) |
| fork | 상태를 바꿔 새 분기 생성 |
| 체크포인트 복구(resume) | 중단된 실행을 이어서 진행 |
| [LangGraph Studio](#langgraph-studio) | 위 기능을 UI로 제공 |
| [postgres-saver](#postgres-saver) | 체크포인트를 영속 저장하는 백엔드 |

## 더 읽을거리
- [LangGraph time travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel) — replay·fork·as_node·서브그래프 설명과 코드(열어서 확인).
