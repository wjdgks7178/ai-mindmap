# dataclass 상태

> LangGraph의 상태(State)를 **파이썬 `dataclass`로 정의**하는 방식. `TypedDict`처럼 가볍고 빠르면서, **기본값**을 줄 수 있다는 점이 다르다.

## 쉽게 말하면
상태는 에이전트의 "작업 메모장 양식"이다. TypedDict는 칸 이름만 적힌 빈 양식이고, dataclass는 칸마다 **미리 채워진 값(기본값)**이 있는 양식이다. 아무것도 안 넣어도 `count=0`처럼 시작값이 있다.

## 자세히
(2026-12-19, LangGraph 공식 문서 "Graph API"를 열어 읽고 정리)
- **세 가지 선택지**: `TypedDict`(표준, 성능 권장), `dataclass`(**기본값이 필요할 때**), Pydantic `BaseModel`(**검증이 필요할 때**). 문서는 "성능을 위해 TypedDict나 dataclass를 선호하라"고 한다.
- **dataclass의 자리**: TypedDict와 같은 성능 선호 쪽에 있으면서 기본값을 지원한다.
- **제약**: `create_agent`의 상태 스키마로는 TypedDict만 쓸 수 있고 Pydantic도 지원하지 않는다(문서 기준).
- **리듀서**: 키마다 리듀서를 둘 수 있고, 없으면 갱신이 이전 값을 덮어쓴다. `Annotated[list[str], operator.add]`처럼 붙인다. dataclass 필드에도 같은 방식으로 `Annotated`를 쓰는 것이 일반적이다(이 설명은 일반 패턴이며 문서 예제는 직접 확인하지 못함).
- **스키마 변경 주의**: 키 이름을 바꾸면 기존 스레드에 저장된 값이 사라지고, 같은 키의 타입을 비호환으로 바꾸면 이전 상태가 깨질 수 있다. 키를 추가·삭제하는 것은 양방향 호환이다.
- **고르는 법**: 기본값이 필요 → dataclass, 순수 속도·단순함 → TypedDict, 입력 검증 → Pydantic.

## 그림으로 보기
```mermaid
flowchart TD
    Q{"상태 스키마 선택"}
    Q -->|"단순·빠름"| T["TypedDict"]
    Q -->|"기본값 필요"| D["dataclass"]
    Q -->|"검증 필요"| P["Pydantic BaseModel"]
```
```mermaid
flowchart LR
    S["상태 스키마"] --> N["노드가 읽고 갱신"] --> R["리듀서가 합침"]
```

## 예시
```python
from dataclasses import dataclass, field
from typing import Annotated
import operator

@dataclass
class State:
    topic: str = ""
    retries: int = 0
    notes: Annotated[list[str], operator.add] = field(default_factory=list)
```
(개념 예시. 실제 동작은 공식 문서의 버전별 설명 확인)
- 교육 포인트: "처음부터 빈 칸이 아니라 기본값이 있는 양식"이라는 비유로 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| dataclass | 기본값 지원, 성능 선호 쪽 |
| TypedDict | 가장 가볍고 표준 |
| Pydantic | 검증 가능, 성능은 덜 권장 |
| [TypedDict vs Pydantic](#typeddict-vs-pydantic) | 두 방식 비교 노드 |
| [리듀서](#langgraph-reducer) | 갱신을 합치는 규칙 |

## 더 읽을거리
- [LangGraph: Graph API (공식 문서)](https://docs.langchain.com/oss/python/langgraph/graph-api) — 상태 스키마 3종·리듀서·스키마 변경 주의.
