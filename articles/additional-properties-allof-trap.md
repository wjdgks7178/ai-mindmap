# additionalProperties와 allOf 함정

> JSON Schema에서 `additionalProperties: false`는 **같은 서브스키마 안에 선언된 속성만** 허용 목록으로 인식한다. `allOf`로 스키마를 합성하면 합성한 쪽에서 선언한 속성이 **"추가 속성"으로 간주되어 거부**되는 함정이 생긴다.

## 쉽게 말하면
회사 출입 명단이 부서별로 따로 있고, 각 부서 경비원이 "자기 부서 명단에 없는 사람은 모두 출입 금지"라고 하면, 다른 부서 직원은 합법적인 직원인데도 막힌다. 각 경비원이 다른 부서 명단을 보지 못하기 때문이다.

## 자세히
(JSON Schema 공식 문서 "object" 참조를 2026-12-14에 읽었다.)
- **`additionalProperties`(문서)**: `properties`에 없고 `patternProperties`에도 안 맞는 속성의 처리를 정한다. 기본은 **허용**, `false`면 금지, 스키마를 주면 그 스키마를 만족해야 한다.
- **함정(문서)**: `additionalProperties`는 **자신과 같은 서브스키마에서 선언된 속성만** 인식한다. `allOf`로 합쳐도 이 점은 바뀌지 않아, `allOf` 서브스키마에서 선언된 속성은 바깥 스키마 관점에서 "추가"다.
- **문서의 예(주소 스키마)**: `allOf` 서브스키마가 `street_address`, `city`, `state`를 선언·필수로 하고 `additionalProperties: false`를 둔다. 바깥 스키마는 `type`(`residential` 또는 `business`)을 필수로 추가한다. 이때 `type`이 있는 데이터는 **`type`이 추가 속성으로 간주되어 실패**하고, `type`이 없는 데이터는 바깥의 `required`에서 실패한다. 어느 쪽이든 통과 불가능한 스키마가 된다.
- **우회(문서)**: `additionalProperties`를 **바깥 스키마로 옮기고** 확장하는 스키마의 속성을 **다시 선언**한다. 문서는 이 방식이 선언 반복을 낳는다고 인정한다.
- **더 나은 해법**: 2019-09 드래프트에서 생긴 [unevaluatedProperties](#unevaluated-properties)는 서브스키마에서 검증을 통과한 속성까지 인식해 재선언이 필요 없다.
- **LLM 구조화 출력에서의 의미(해석)**: LLM 출력 스키마에서 "정의되지 않은 필드 금지(`additionalProperties: false`)"가 자주 요구된다. `allOf`로 만든 합성 스키마에 이를 쓰면 이 함정이 생기므로, 합성을 풀어 한 객체에 속성을 모두 선언하는 편이 안전하다.

## 그림으로 보기
```mermaid
flowchart TD
  A["allOf 서브스키마<br/>street·city·state + additionalProperties:false"] --> X["type은 추가 속성으로 간주 → 거부"]
  B["바깥 스키마<br/>type 필수"] --> Y["type 없으면 required 실패"]
  X --> N["어느 쪽도 통과 불가"]
  Y --> N
```
```mermaid
flowchart LR
  F1["해법 1: 바깥으로 이동 + 속성 재선언"] --- F2["해법 2: unevaluatedProperties"]
```

## 예시
```json
{
  "allOf": [{
    "type": "object",
    "properties": {"street_address": {"type":"string"}, "city": {"type":"string"}, "state": {"type":"string"}},
    "required": ["street_address","city","state"],
    "additionalProperties": false
  }],
  "properties": {"type": {"enum": ["residential","business"]}},
  "required": ["type"]
}
```
- 위 스키마는 `{"street_address":"…","city":"…","state":"…","type":"business"}`를 거부한다(문서의 설명).
- 교육 소재: 부서별 출입 명단 비유로 스키마 합성의 범위 문제 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `additionalProperties` | 같은 서브스키마의 선언만 인식 |
| [`unevaluatedProperties`](#unevaluated-properties) | 서브스키마에서 검증된 속성도 인식 |
| `allOf` | 모든 서브스키마를 만족해야 함 |
| `properties` | 허용 속성 선언 |

## 더 읽을거리
- [Object (JSON Schema 문서)](https://json-schema.org/understanding-json-schema/reference/object) — additionalProperties, allOf 함정, unevaluatedProperties(직접 읽음).
