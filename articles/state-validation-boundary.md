# 입력 경계에서 검증하기

> LangGraph에서 **Pydantic으로 상태를 정의하면 검증은 첫 노드의 입력에만 실행**된다. 그러므로 외부(사용자·API)에서 들어오는 값은 **그래프 입구에서 검증**하고, 이후 노드가 만드는 값은 별도로 신경 써야 한다. "경계에서 검증, 안쪽은 신뢰" 설계.

## 쉽게 말하면
공항의 **입국 심사대**다. 외국에서 오는 사람은 입구에서 여권을 검사하지만, 일단 입국한 뒤 건물 안의 각 방마다 다시 여권을 보지는 않는다. 입구 심사가 허술하면 안에서는 걸러낼 수 없다.

## 자세히
(LangGraph 문서 *Define and update state*, 직접 읽음)
- **Pydantic `BaseModel` 상태**: 실행 중 값 검증이 필요할 때 쓴다. 단 **검증은 첫 번째 노드의 입력에서만** 실행되고, 이후 노드나 출력에서는 실행되지 않는다. 잘못된 입력은 검증 오류를 낸다. 그래프의 **출력은 Pydantic 객체가 아니라 일반 dict**다.
- **성능**: Pydantic 검증은 느릴 수 있어 성능이 중요한 그래프는 `dataclass`를 권한다(문서에 예시는 없음).
- **설계 원칙(해석)**
  1. **입구(첫 노드·진입 API)**에서 타입·범위·필수값을 검증한다. 길이 제한·허용 값 목록·단위 같은 비즈니스 규칙도 여기.
  2. 안쪽 노드가 쓰는 값(모델 출력 등)은 **자기 책임으로 검증**한다. 모델 출력은 구조화 출력·재시도로 다룬다.
  3. 검증 실패는 **명확한 오류로 중단**(빠른 실패)하고, 사용자에게는 고칠 수 있는 메시지를 준다.
  4. 입력 스키마(`input_schema`)로 호출자 계약을 좁혀 두면 불필요한 키가 들어오는 것도 막는다([입출력 스키마 분리](#input-output-schema-split)).

## 그림으로 보기
```mermaid
flowchart LR
    U["외부 입력"] --> V["입구 검증<br/>Pydantic"]
    V -- 실패 --> E["오류로 중단"]
    V -- 통과 --> N1["노드 1"] --> N2["노드 2<br/>재검증 안 됨"] --> O["출력 dict"]
```
```mermaid
flowchart TD
    A["첫 노드 입력"] --> A1["검증 실행"]
    B["이후 노드·출력"] --> B1["자동 검증 없음<br/>직접 확인"]
```

## 예시
```python
from pydantic import BaseModel, field_validator

class State(BaseModel):
    email: str
    amount: int
    @field_validator("amount")
    @classmethod
    def positive(cls, v):
        if v <= 0: raise ValueError("금액은 1 이상")
        return v
# graph.invoke({"email": "a@b.com", "amount": -5})  → 첫 노드 입력 단계에서 검증 오류
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [dataclass 상태](#dataclass-state) | 검증 없이 가볍다 |
| [Pydantic 검증기](#pydantic-validators) | 필드 규칙을 직접 추가하는 방법 |
| 구조화 출력 | 모델 출력의 형식을 강제. 입구 검증은 외부 입력용 |

## 더 읽을거리
- [LangGraph: Define and update state — Pydantic state](https://docs.langchain.com/oss/python/langgraph/graph-api-state.md) — 검증은 첫 노드 입력에만, 출력은 dict(직접 읽음).
