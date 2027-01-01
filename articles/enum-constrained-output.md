# enum 제약 출력

> LLM이 **허용된 값의 목록(enum) 안에서만** 값을 고르도록 출력 형식을 제약하는 방법. 고정 측면 분류 체계에서 "음식·서비스·가격·기타 중 하나"만 나오게 할 때 쓴다. Claude API의 **구조화 출력(JSON 스키마)** 과 **strict 도구 사용**이 이를 지원한다.

## 쉽게 말하면
설문지의 객관식 보기처럼 **보기 밖의 답은 쓸 수 없게** 하는 것이다. 자유롭게 쓰게 하면 "서비스/응대/접객/직원 태도"처럼 표현이 제각각이라 집계가 안 된다. enum으로 묶으면 모두 '서비스' 한 칸에 모인다.

## 자세히
(Anthropic 「Structured outputs」 문서를 직접 읽고 정리. 2027-01-01. API 이름·모델 목록은 바뀔 수 있다.)
- **구조화 출력의 구성**: **JSON 출력**(`output_config.format`에 `type: "json_schema"`와 스키마를 전달)과 **strict 도구 사용**(도구에 `strict: true`). 스키마를 보내면 Claude의 최종 응답이 그 스키마를 따르는 JSON으로 온다. 문서는 잘못된 JSON, 필드 누락, 타입 불일치가 **주의 깊은 프롬프트로도** 생길 때 쓰라고 한다.
- **enum의 위치**: JSON 스키마의 표준 키워드 `enum`으로 문자열 값을 허용 목록으로 제한한다. 문서의 스트리밍 절은 "`enum`, `const`, `format`, `pattern`이 있는 문자열은 **한꺼번에** 도착할 수 있다"고 쓴다.
- **스키마 예(일반 원칙)**:
  ```json
  {"type":"object","properties":{
     "aspect":{"type":"string","enum":["음식 품질","서비스","가격","분위기","청결","기타"]},
     "sentiment":{"type":"integer"}},
   "required":["aspect","sentiment"],"additionalProperties":false}
  ```
  객체의 **모든 키를 스키마에 나열**해야 하며(맵·딕셔너리는 키가 없어 채울 수 없음), 예시 요청은 `additionalProperties: false`를 쓴다.
- **유의점(문서)**: ① 응답을 파싱하기 전에 **stop reason**을 확인(거절·토큰 한도로 일찍 끝날 수 있음) ② **문자열 길이** 등 일부 제약은 **API가 강제하지 않으므로** 코드에서 검증 ③ 드물게 스키마와 맞지 않는 응답이 올 수 있다 ④ 스키마 컴파일로 큰 스키마는 **지연**이 늘고, 출력 형식을 설명하는 시스템 프롬프트가 자동 추가되어 **입력 토큰이 약간 증가** ⑤ 스키마를 바꾸면 **프롬프트 캐시가 무효화**된다 ⑥ **인용(citations)** 과 **메시지 프리필**과는 함께 쓸 수 없다.
- **운영 팁(일반 원칙)**: enum 목록에 **"기타"**를 두고 주기적으로 검토하면 범주 체계가 낡는 것을 막을 수 있다([기타 범주 승격](#other-category-promotion), [분류 체계 표류](#taxonomy-drift)). **개인정보(PHI)는 enum 값에 넣지 않는다**(스키마는 별도 캐시되므로 문서가 경고).

## 그림으로 보기
```mermaid
flowchart LR
  P["프롬프트 + 리뷰"] --> S["JSON 스키마<br/>aspect: enum"]
  S --> M["LLM 제약 생성"]
  M --> O["허용 값 안의 JSON"]
  O --> V["코드 검증<br/>stop reason·길이"]
```
```mermaid
flowchart TD
  A["자유 라벨: 서비스/응대/접객…"] --> X["집계 어려움"]
  B["enum: 서비스"] --> Y["한 칸에 집계"]
```

## 예시
- VoC 분류: `aspect` enum에 6개 범주를 넣고 리뷰마다 (aspect, sentiment) 쌍을 받아 월별 집계표를 만든다.
- 교육: 같은 리뷰 20개를 자유 라벨과 enum으로 각각 분류해 라벨 종류 수와 집계 가능성을 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| enum 제약 출력 | 허용 값 목록 안에서만 선택 |
| 자유 라벨 | LLM이 즉흥으로 이름을 붙임 |
| [고정 측면 분류 체계](#fixed-aspect-taxonomy) | enum을 쓰는 상위 개념 |
| [LLM JSON 추출](#llm-json-extraction) | 스키마로 구조화 데이터를 뽑는 일반 기법 |
| [프롬프트로 부탁](#prompt-engineering) | 모델에게 부탁 — 형식 강제와 다름 |

## 더 읽을거리
- [Structured outputs (Anthropic 문서)](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — JSON 출력·strict 도구·주의점(직접 읽음).
