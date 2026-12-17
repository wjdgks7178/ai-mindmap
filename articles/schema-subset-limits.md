# 지원 스키마 제한

> 구조화 출력·strict 도구 사용은 JSON Schema **전체가 아니라 일부 하위 집합**만 지원한다. 재귀·`oneOf`·숫자/문자열 길이 제약 등을 쓰면 400 오류가 나거나(또는 SDK가 조용히 바꿔 보낸다) 보장이 약해진다.

## 쉽게 말하면
자동 문 인식기가 "정해진 모양의 열쇠"만 받는 것과 같다. 열쇠 규칙(스키마)이 지나치게 복잡하면 기계가 못 읽는다. 그래서 규칙을 단순한 모양으로 고쳐 쓰고, 못 맞춘 세부 조건은 문 안쪽에서 사람(코드)이 다시 확인한다.

## 자세히
(Anthropic *Structured outputs* 문서, 2026-12-17 직접 읽음)
- **지원**: object·array·string·integer·number·boolean·null, `enum`·`const`(문자열·숫자·불리언·null만), `anyOf`, `allOf`(일부 제외), `$ref`·`$defs`, `default`, `required`, `additionalProperties`(**반드시 `false`**), 문자열 형식(`date-time`, `date`, `email`, `uri`, `uuid` 등), 배열 `minItems`는 **0 또는 1만**.
- **미지원**: 재귀 스키마, `oneOf`(→ `anyOf`로), `not`, 외부 `$ref`, 숫자 제약(`minimum`·`maximum`·`multipleOf`), 문자열 제약(`minLength`·`maxLength`), `additionalProperties`가 `false` 이외인 경우. 쓰면 400 오류.
- **정규식 `pattern`**: 단순한 것은 가능(`^…$`, `*`·`+`·`?`, 문자 클래스, 그룹). 역참조, lookahead/lookbehind, `\b`는 불가.
- **SDK 변환**: SDK 도우미는 미지원 제약을 스키마에서 빼고 **필드 설명에 문장으로 옮기며**, 응답은 원래 제약으로 다시 검증한다. 도우미 없이 원본 스키마를 보내면 `minimum` 위반은 잡히지 않는다.
- **임의 키 객체**: 키를 미리 못 적으면 `{key, value}` 객체의 배열로 설계(맵은 `{}`만 가능).
- **속성 순서**: 필수 속성이 먼저, 선택 속성이 나중에 출력된다.
- **복잡도 한도**: strict 도구 20개, 선택 파라미터 합 24개, union 타입 파라미터 16개, 컴파일 타임아웃 180초. 줄이는 순서: 중요한 도구만 strict → 선택 파라미터를 필수로 → 중첩 평탄화 → 요청 분할.

## 그림으로 보기
```mermaid
flowchart TD
    S["내 스키마"] --> C{"지원 기능만?"}
    C -->|"예"| OK["그대로 사용"]
    C -->|"제약 있음"| H["SDK 도우미: 설명으로 이동"]
    H --> V["응답을 원래 제약으로 재검증"]
    C -->|"재귀·oneOf"| E["400 오류: 다시 설계"]
```
```mermaid
flowchart LR
    A["oneOf"] -->|"바꾸기"| B["anyOf"]
    C["maxLength"] -->|"옮기기"| D["description + 코드 검증"]
    E["자유 키 맵"] -->|"바꾸기"| F["key·value 배열"]
```

## 예시
- 나이 필드 `{"type":"integer","minimum":0,"maximum":120}` → 스키마에선 `integer`만 두고 설명에 "0~120"을 적은 뒤 응답을 받으면 `assert 0<=age<=120`.
- 상품 속성처럼 키가 제각각인 데이터: `[{"key":"color","value":"red"}]` 형태로.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [JSON 스키마](#json-schema) | 규칙을 적는 전체 언어 |
| [구조화 출력](#structured-outputs) | 이 하위 집합으로 응답 형식을 보장 |
| [엄격한 도구 사용](#strict-tool-use) | 같은 한계를 도구 인자에 적용 |
| [제약 디코딩](#constrained-decoding) | 한계가 생기는 기술적 이유(스키마→문법 컴파일) |

## 더 읽을거리
- [Structured outputs (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — 지원/미지원 표, 복잡도 한도(직접 읽음).
