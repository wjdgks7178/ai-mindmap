# Pydantic 검증기

> Pydantic 검증기(validator)는 **데이터가 모델에 들어올 때 값을 검사·변환하는 규칙**이다. LangGraph 상태를 Pydantic 모델로 정의하면 노드로 들어오는 값이 이 규칙을 통과해야 한다. 필드 단위와 모델 단위가 있고, before/after/wrap/plain 네 가지 실행 시점이 있다.

## 쉽게 말하면
공항 보안 검색대와 같다. 승객(데이터)이 탑승구에 닿기 전에 "신분증 확인, 짐 검사"를 거친다. 규칙을 통과하면 들어가고, 아니면 이유와 함께 되돌려진다. before는 입국 서류가 제출된 **직후 원본 상태**에서, after는 서류가 **정식 형식으로 정리된 뒤** 확인하는 것과 같다.

## 자세히
(2026-12-19, Pydantic v2 공식 문서 "Validators"를 열어 읽고 정리. 페이지에 AI 에이전트가 URL에 파라미터를 붙이라는 문구가 있었으나 요청과 무관하여 무시함)
- **필드 검증기**(`@field_validator` 또는 `Annotated`): 값을 받아 **(변환했을 수도 있는) 값을 반드시 반환**한다.
  - **after**(기본): Pydantic 내부 검증 뒤. 값이 이미 필드 타입이라 가장 쓰기 쉽다.
  - **before**: 파싱·강제변환 전 원본 입력. 타입은 `Any`. 반환값은 이후 어노테이션으로 다시 검증된다.
  - **plain**: before처럼 먼저 실행되지만 **즉시 검증을 끝내** 다른 검증기와 Pydantic의 타입 검사를 건너뛴다.
  - **wrap**: `handler`를 받아 검증 앞뒤로 코드를 넣고, `try/except`로 감싸거나 일찍 반환하거나 핸들러를 건너뛸 수 있다.
- **모델 검증기**(`@model_validator`): after는 **`self`를 반환**하는 인스턴스 메서드(초기화 뒤 훅), before는 원본 입력(보통 dict)을 받는 클래스메서드, wrap은 `handler`를 쓴다.
- **오류**: 대개 `ValueError`. `AssertionError`는 파이썬 `-O` 옵션에서 assert가 생략되어 위험. 사용자 지정 오류 유형은 `PydanticCustomError`.
- **ValidationInfo**: 이미 검증된 필드(`data`), 사용자 컨텍스트(`context`), 모드(`python`·`json`·`strings`), 현재 필드명을 제공한다.
- **순서(Annotated)**: before·wrap은 **오른쪽→왼쪽**, after는 그 뒤 **왼쪽→오른쪽**.
- **주의**: 기본값은 기본적으로 검증하지 않아 검증기가 돌지 않는다.
- **LangGraph와의 관계**: 공식 그래프 문서는 검증이 필요할 때 Pydantic을 쓰되 성능상 TypedDict·dataclass를 권한다. [dataclass 상태](#dataclass-state)·[TypedDict vs Pydantic](#typeddict-vs-pydantic) 참고.

## 그림으로 보기
```mermaid
flowchart LR
    R["원본 입력"] --> B["before 검증기"] --> T["타입 파싱·변환"] --> A["after 검증기"] --> O["검증된 값"]
```
```mermaid
flowchart TD
    V["검증기 종류"] --> V1["after: 정리된 값 확인(기본)"]
    V --> V2["before: 원본을 먼저 다듬기"]
    V --> V3["plain: 즉시 종료"]
    V --> V4["wrap: 앞뒤 감싸기"]
```

## 예시
```python
from pydantic import BaseModel, field_validator

class Ticket(BaseModel):
    priority: int
    @field_validator("priority")
    @classmethod
    def in_range(cls, v):
        if not 1 <= v <= 5:
            raise ValueError("priority는 1~5")
        return v
```
- 교육 포인트: LLM이 낸 JSON을 다음 단계에 넘기기 전에 **형식·범위 검사**를 하는 장치로 소개.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 필드 검증기 | 값 하나를 검사·변환 |
| 모델 검증기 | 필드 간 관계까지 모델 전체를 검사 |
| [TypedDict](#typeddict-vs-pydantic) | 검증 없이 모양만 선언 |
| [dataclass 상태](#dataclass-state) | 기본값 제공, 검증은 제한적 |

## 더 읽을거리
- [Pydantic Validators (공식 문서)](https://pydantic.dev/docs/validation/latest/concepts/validators/) — 필드·모델 검증기와 실행 순서.
- [LangGraph Graph API (공식 문서)](https://docs.langchain.com/oss/python/langgraph/graph-api) — 상태 스키마로서의 Pydantic.
