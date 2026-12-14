# Pydantic 자동 변환

> Pydantic은 기본(lax 모드)에서 입력을 필드 타입에 맞게 **자동으로 변환**한다(`"30"` → `30`). 엄격(strict) 모드를 켜면 이런 변환을 거부하고 타입이 정확히 맞아야 통과한다.

## 쉽게 말하면
식당 주문서에 "수량: 삼(三)"이라고 적혀 있을 때, 친절한 직원은 3으로 이해해 처리하고(lax), 엄격한 직원은 "숫자 3으로 써 주세요"라며 돌려보낸다(strict). 친절하면 편하지만 의도하지 않은 입력이 통과할 수 있다.

## 자세히
(Pydantic 공식 문서의 "Conversion Table"과 "Strict Mode"를 2026-12-14에 읽었다.)
- **lax 모드(기본, 문서)**: 합리적인 변환이 있으면 여러 입력 타입을 필드 타입으로 바꾼다. 예: `int` 필드는 문자열 `'30'`을 받아 `30`으로 변환한다(표의 행: "유효한 정수여야 함, 예 `123`", strict 체크 없음).
- **strict 모드(문서)**: 변환 표에서 **Strict 열에 체크된 변환만** 허용한다. `'30'`→`int`는 거부된다.
- **입력 출처(문서)**: Python 입력과 JSON 입력이 다르다. 예: `bytes`→`str`(UTF-8 디코딩)은 Python 전용, JSON의 `float`→`Decimal`은 JSON 전용(일부는 JSON에서 strict도 허용). JSON 입력은 상대적으로 더 느슨하다(예: `date`를 문자열로 받는 것은 `validate_json(..., strict=True)`에서 OK, Python 입력은 오류).
- **strict를 켜는 네 가지 방법(문서)**
  1. 호출 단위: `MyModel.model_validate({'x': '123'}, strict=True)` → `ValidationError`.
  2. 필드 단위: `age: int = Field(strict=True)` 또는 `Annotated[int, Field(strict=True)]`.
  3. 메타데이터·별칭: `Annotated[UUID, Strict()]`, `StrictInt`, `StrictStr`, `StrictBool`, `StrictFloat`, `StrictBytes`.
  4. 모델 전체: `model_config = ConfigDict(strict=True)`. 개별 필드는 `Field(strict=False)`로 예외를 둘 수 있다.
- **주의(문서)**: 기존 애플리케이션에서 strict를 켜면 **변환에 의존하던 호출자가 깨질 수 있어** 배포 중 검증 실패를 모니터링하라고 한다.
- **언제 어느 쪽(제안)**: 사람이 쓴 폼이나 CSV는 lax가 편하다. **LLM 출력이나 금융 값**처럼 의도치 않은 변환(`"true"`, `"1e3"` 등)이 위험한 곳은 strict나 명시적 변환을 고려한다.

## 그림으로 보기
```mermaid
flowchart TD
  I["입력 '30' (문자열)"] --> M{"모드"}
  M -- "lax (기본)" --> L["int 30으로 변환 통과"]
  M -- "strict" --> S["ValidationError"]
```
```mermaid
flowchart LR
  A["호출 단위 strict=True"] --- B["필드 단위 Field(strict=True)"] --- C["Strict 별칭 StrictInt"] --- D["모델 ConfigDict(strict=True)"]
```

## 예시
```python
from pydantic import BaseModel, ConfigDict

class Item(BaseModel):
    model_config = ConfigDict(strict=True)
    qty: int

Item(qty=3)       # OK
Item(qty="3")     # ValidationError
```
- 업무: LLM이 `"qty": "3"`처럼 문자열로 숫자를 내는 경우 lax면 통과, strict면 재시도 신호가 된다.
- 교육 소재: "친절한 변환"이 때로는 버그를 숨긴다는 데이터 검증 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| lax | 가능한 변환을 해 줌 |
| strict | 타입이 정확해야 통과 |
| 변환(coercion) | 값의 타입을 바꾸는 것 |
| 검증(validation) | 값이 규칙에 맞는지 확인 |

## 더 읽을거리
- [Conversion Table (Pydantic)](https://pydantic.dev/docs/validation/latest/concepts/conversion_table/) — lax·strict와 입력 출처(직접 읽음).
- [Strict Mode (Pydantic)](https://pydantic.dev/docs/validation/latest/concepts/strict_mode/) — strict 켜는 4가지 방법(직접 읽음).
