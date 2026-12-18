# 스트리밍과 내부 상태 노출

> LangGraph에서 출력 스키마로 최종 결과의 필드를 제한해도, **스트리밍(`stream_mode="values"`)으로 실행 과정을 받으면 내부(private) 키가 함께 나올 수 있다**. "최종 응답엔 안 나가니 안전하다"는 가정이 스트림에서 깨지는 함정이다.

## 쉽게 말하면
식당에서 **완성된 접시만 손님 앞에 내도록** 규칙을 정했는데, 주방 유리창으로 조리 과정을 생중계하면 재료 메모까지 다 보인다. 결과물을 가려도 **과정을 흘려보내면** 같은 정보가 새 나간다.

## 자세히
(LangGraph 문서 *Define and update state*, 직접 읽음)
- **사실 확인**: 문서는 private 키가 **`stream_mode="values"` 출력에는 여전히 나타난다**고 적고, **`output_keys`로 스트리밍되는 채널을 제한**하라고 한다. 반면 `invoke`는 출력 스키마의 필드만 반환한다.
- **왜 문제인가(해석)**: 검색된 원문, 내부 점수, 시스템 프롬프트 조각, 다른 사용자 데이터가 들어 있는 키를 private으로 두었다면, 이를 스트림으로 클라이언트에 그대로 전달하는 서버에서 **개인정보·내부 로직 노출**이 생길 수 있다.
- **대응**
  1. 스트림 모드·`output_keys`를 서버에서 **허용 목록**으로 고정하고 클라이언트가 임의로 못 바꾸게 한다.
  2. 클라이언트에 보내기 전 서버에서 **필드를 걸러 내는 계층**을 둔다.
  3. 민감 값은 상태에 넣지 않고(참조 ID만 저장) 필요한 노드에서 조회한다.
  4. 로그·트레이싱 도구에도 같은 값이 남는지 확인한다.
- **교훈**: 스키마는 *반환값의 계약*이지 *접근 제어*가 아니다. 보안 요구는 별도의 경계로 구현한다.

## 그림으로 보기
```mermaid
flowchart TD
    G["그래프 실행"] --> I["invoke: 출력 스키마만 반환"]
    G --> S["stream values: 상태 갱신을 순서대로 전달"]
    S --> L["private 키 노출 가능"]
    L --> F["output_keys + 서버 필터로 차단"]
```
```mermaid
flowchart LR
    N["노드: private_data 생성"] --> ST["스트림 이벤트"]
    ST --> SV["서버"]
    SV --> FILTER["허용 키만 통과"]
    FILTER --> C["클라이언트"]
```

## 예시
```python
# 서버에서 클라이언트가 보는 키를 고정
for chunk in graph.stream(inputs, stream_mode="values", output_keys=["answer"]):
    send_to_client(chunk)      # private_data 는 포함되지 않음
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [내부 전용 채널](#private-state-channels) | 숨기려는 키. 이 노드는 그 키가 스트림에서 새는 경우 |
| 프롬프트 인젝션 유출 | 공격으로 모델이 내용을 말하게 함. 이쪽은 설계상의 전달 경로 |
| [그래프 입출력 계약](#api-contract-graph) | 합의한 인터페이스. 노출 방지는 그 계약 + 서버 필터 |

## 더 읽을거리
- [LangGraph: Define and update state — Private state](https://docs.langchain.com/oss/python/langgraph/graph-api-state.md) — private 키가 values 스트림에 나타나며 `output_keys`로 제한(직접 읽음).
