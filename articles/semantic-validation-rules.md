# 의미·업무 규칙 검증

> JSON 스키마가 확인하지 못하는 "값들 사이의 관계와 현실성"을 코드로 검사하는 단계. 형식이 맞아도 종료일이 시작일보다 빠르거나 합계가 안 맞는 출력은 걸러야 한다.

## 쉽게 말하면
양식의 칸을 모두 채웠다고 서류가 맞는 것은 아니다. 생년월일은 숫자 8자리로 적혔어도 미래 날짜일 수 있다. 접수 창구의 형식 검사(스키마)를 통과한 뒤, 담당자가 "내용이 말이 되는지" 한 번 더 보는 것이 의미 검증이다.

## 자세히
(Pydantic 검증기 공식 문서와 Instructor 문서 직접 확인 2026-12. OpenAI 문서도 업무 규칙은 스키마가 표현하지 못해 코드에서 검증해야 한다고 적는다.)
- **스키마가 못 하는 것**: 필드 간 관계(종료일 ≥ 시작일), 합계 일치, 존재 여부(고객 ID가 DB에 있나), 도메인 규칙(할인율 ≤ 승인 한도), 출처 일치(인용문이 원문에 있나). Claude의 구조화 출력은 `minimum`·`maxLength` 같은 수치·길이 제약도 지원하지 않으므로 이런 규칙은 코드 검증으로 옮겨야 한다([Structured Outputs strict](#structured-outputs-strict)).
- **Pydantic 도구**: 한 필드 로직은 `field_validator`(`mode='after'`는 타입 변환 뒤, `'before'`는 원본 입력), 여러 필드 규칙은 `model_validator(mode='after')`가 가장 깔끔하다. 이 시점엔 모든 필드가 이미 검증돼 있고 인스턴스를 반환해야 한다. 필드 검증기는 앞서 정의된 필드만 볼 수 있다(정의 순서대로 검증). 오류는 보통 `ValueError`, 오류 유형을 구분해야 하면 `PydanticCustomError`.
- **교차 필드 예**: 비밀번호와 확인 값이 같지 않으면 `ValueError`를 낸다(공식 예). 같은 방식으로 `end_date < start_date`를 거른다.
- **컨텍스트 기반 검증(Instructor)**: 원문을 `context`로 넘겨 검증기가 "모델이 말한 근거 인용문이 정말 원문에 있나"를 확인하고 없으면 재요청한다. 환각 방지 장치로 쓸 만하다.
- **LLM 검증기**: Instructor의 `llm_validator`처럼 모델로 규칙을 검사할 수 있지만 비용과 불안정성이 있으니 가능한 한 결정적 코드를 먼저 쓴다.
- **실패 후 처리**: 오류를 다음 시도에 되먹임하는 방법은 [검증 오류 되먹임](#validation-error-feedback), 끝내 실패하면 사람에게 넘긴다.

## 그림으로 보기
```mermaid
flowchart LR
  O["모델 출력"] --> S["스키마 검증: 형식"]
  S --> R["업무 규칙 검증: 관계·현실성"]
  R -->|통과| OK["사용"]
  R -->|실패| F["재시도 또는 사람 검토"]
```
```mermaid
flowchart TD
  X["start_date, end_date"] --> V{"end ≥ start"}
  V -->|아니오| E["ValueError: 종료일이 빠름"]
  Y["인용문"] --> V2{"원문에 존재"}
  V2 -->|아니오| E2["환각 의심 재요청"]
```

## 예시
계약서에서 `amount`, `tax`, `total`을 추출했다. 스키마는 모두 숫자라 통과했지만, 모델 검증기가 `total == amount + tax`를 확인해 어긋난 건을 걸러 사람 검토 큐로 보냈다(가상 사례).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [스키마 검증](#schema-validation) | 형식·타입 검사 |
| 의미·업무 규칙 검증 | 값의 관계와 현실성 검사 |
| 필드 검증기 | 한 필드 기준 |
| 모델 검증기 | 여러 필드 교차 규칙 |

## 더 읽을거리
- [Validators (Pydantic 문서)](https://pydantic.dev/docs/validation/latest/concepts/validators/) — field/model 검증기와 교차 필드 예(직접 확인).
- [Reask validation (Instructor)](https://python.useinstructor.com/concepts/reask_validation/) — 컨텍스트 기반·LLM 검증기와 재요청(직접 확인).
