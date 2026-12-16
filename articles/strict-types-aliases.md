# StrictInt 등 strict 별칭

> Pydantic에서 **필드 타입 자체를 엄격하게** 지정하는 방법. `StrictInt`, `StrictStr`, `StrictBool`, `StrictFloat`, `StrictBytes`를 쓰면 그 필드는 자동 변환(코어션) 없이 정확한 타입만 받는다.

## 쉽게 말하면
기본 Pydantic은 너그러운 접수 창구다. 숫자 칸에 "123"이라고 적어도 알아서 123으로 고쳐 받는다. strict 별칭을 쓰면 "이 칸은 숫자만, 글자 '123'은 반려"로 바뀐다.

## 자세히
Pydantic 문서 *Strict Mode*(pydantic.dev, 열람 2026-12):
- **기본(lax)**: 변환 가능하면 변환. `int` 필드에 `'123'` → `123`. **strict**: 이미 올바른 타입이 아니면 거부. `'123'`은 "Input should be a valid integer". JSON 입력은 더 느슨(예: 날짜·시간은 JSON 문자열 허용).
- **strict를 켜는 4가지 방법**: ① 호출별 `model_validate(..., strict=True)` ② 필드별 `Field(strict=True)` ③ **strict 타입**: `Annotated[T, Strict()]` 또는 별칭 `StrictInt`·`StrictStr`·`StrictBool`·`StrictFloat`·`StrictBytes`(`age: StrictInt` = `Annotated[int, Strict()]`) ④ 모델 전체 `ConfigDict(strict=True)`(필드별로 `Field(strict=False)`로 예외).
- **직접 실행(Pydantic 2.13.5, 내 환경)**: `int` 필드는 `'123'`→`age=123`, 그리고 `True`→`age=1`(lax는 불리언도 정수로). `StrictInt`는 `'123'`과 `True` 모두 **"Input should be a valid integer"**로 거부. 즉 `bool`이 `int`의 하위 타입이라 생기는 사고를 막는다.
- **도입 주의(문서)**: 기존 서비스에 strict를 켜면 코어션에 의존하던 호출자가 깨질 수 있으니 **검증 실패를 모니터링하며 롤아웃**.
- **AI 출력 검증과 연결(제안)**: LLM이 JSON을 돌려줄 때 숫자를 문자열로 주는 일이 흔하다. 어디까지 자동 변환을 허용할지 정하고, 돈·수량 같은 중요 필드는 strict로 두고 실패 시 재요청([루프 속 검증기](#verifier-in-loop)).

## 그림으로 보기
```mermaid
flowchart LR
  I["입력 '123'"] --> L{"모드"}
  L -->|"lax"| OK["123으로 변환·통과"]
  L -->|"strict(StrictInt)"| NG["거부: valid integer 아님"]
```
```mermaid
flowchart TD
  S1["호출별 strict=True"] --- S2["Field(strict=True)"] --- S3["StrictInt 별칭"] --- S4["ConfigDict(strict=True)"]
```

## 예시
```python
class Order(BaseModel):
    qty: StrictInt        # '3'이나 True 거부
    note: str             # 나머지는 lax
```
- 교육 활용: lax와 strict 결과를 나란히 출력해 보는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| StrictInt 등 별칭 | 타입 자체를 strict로 |
| `Field(strict=True)` | 필드 설정으로 strict |
| `ConfigDict(strict=True)` | 모델 전체 strict |
| [Pydantic 코어션](#pydantic-coercion) | lax의 자동 변환 |

## 더 읽을거리
- [Pydantic: Strict Mode](https://pydantic.dev/docs/validation/latest/concepts/strict_mode/) — strict 4가지 방법과 롤아웃 주의.
