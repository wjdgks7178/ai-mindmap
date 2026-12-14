# unevaluatedProperties

> JSON Schema 2019-09에서 생긴 `unevaluatedProperties`는 **서브스키마에서 이미 검증을 통과한 속성까지 인식**해 나머지를 제한한다. `allOf`로 합성한 스키마에서 속성을 다시 선언하지 않고도 "정의되지 않은 필드 금지"를 쓸 수 있다.

## 쉽게 말하면
각 부서 명단에 올라 있는 모든 사람을 **본사 경비원이 합쳐서 확인**하는 방식이다. 어느 부서 명단이든 한 곳에 이름이 있으면 통과, 어디에도 없는 사람만 막는다. 부서별 경비원이 따로 판단하던 `additionalProperties`와 다르다.

## 자세히
(JSON Schema 공식 문서 "object" 참조를 2026-12-14에 읽었다.)
- **정의(문서)**: `additionalProperties`처럼 동작하지만 **서브스키마에서 선언된 속성을 인식**할 수 있어 다시 선언할 필요가 없다. 동작 방식은 "성공적으로 검증된 속성을 **수집**해 그것들을 허용 목록으로 취급"하는 것이다.
- **문서의 예**: 주소 스키마를 `allOf`로 합성하고 바깥 수준에 `unevaluatedProperties: false`를 둔다. `type`과 주소 세 필드(street_address, city, state)가 있는 데이터는 **유효**하고, 관련 없는 추가 속성이 있는 데이터는 **무효**다. 즉 합성한 서브스키마의 속성을 모두 인정하면서 그 밖의 필드를 막는다.
- **버전 주의**: 이 키워드는 **draft 2019-09부터** 있다(문서). 이전 드래프트(draft-07 등)를 쓰는 검증기나 API는 지원하지 않을 수 있다. 쓰는 검증기와 LLM API의 지원 여부를 확인한다.
- **`additionalProperties`와의 선택(제안)**
  | 상황 | 권장 |
  |---|---|
  | 한 객체에 속성을 모두 선언 | `additionalProperties: false` |
  | `allOf`·`$ref`로 합성한 스키마 | `unevaluatedProperties: false` |
  | 구버전 드래프트만 지원 | 합성을 풀고 한 곳에 선언 |
- **조건부 서브스키마**: `if/then/else`나 `oneOf`로 일부 서브스키마만 적용되는 경우에도 **실제로 검증된 쪽의 속성**이 수집된다는 점이 `unevaluatedProperties`의 강점이다(문서 설명의 일반화; 세부 규칙은 사양서 확인).

## 그림으로 보기
```mermaid
flowchart TD
  S1["allOf 서브스키마 속성"] --> C["검증 통과 속성 수집"]
  S2["바깥 스키마 속성"] --> C
  C --> U{"수집되지 않은 속성 있나?"}
  U -- "없음" --> OK["유효"]
  U -- "있음" --> NG["무효 (unevaluatedProperties:false)"]
```
```mermaid
flowchart LR
  AP["additionalProperties<br/>같은 서브스키마만 봄"] --- UP["unevaluatedProperties<br/>합성된 결과를 봄"]
```

## 예시
```json
{
  "allOf": [{"$ref": "#/$defs/address"}],
  "properties": {"type": {"enum": ["residential","business"]}},
  "required": ["type"],
  "unevaluatedProperties": false
}
```
- 교육 소재: 확장 가능한 스키마를 설계할 때 "상속처럼 합성하면서도 닫힌 스키마를 유지"하는 방법.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [additionalProperties](#additional-properties-allof-trap) | 같은 서브스키마의 선언만 인식 |
| `unevaluatedProperties` | 검증된 모든 서브스키마의 속성을 인식 |
| `unevaluatedItems` | 배열 항목에 대한 같은 개념(문서에서 직접 확인하지 않음) |

## 더 읽을거리
- [Object (JSON Schema 문서)](https://json-schema.org/understanding-json-schema/reference/object) — unevaluatedProperties 정의와 예(직접 읽음).
