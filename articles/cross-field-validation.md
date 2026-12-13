# 교차 필드 검증

> 교차 필드 검증은 **한 필드만으로는 판단할 수 없는, 여러 필드 값의 관계**(합계=줄 합, 시작일≤종료일)를 검사하는 것이다. Pydantic에서는 `model_validator`로 쓴다. 스키마(타입)를 통과한 JSON도 이 단계에서 걸러질 수 있다.

## 쉽게 말하면
송장에 각 줄의 금액은 숫자로 잘 적혀 있어도 "총액"이 줄 합과 안 맞으면 틀린 송장이다. 칸 하나씩 보는 검사(타입)로는 못 잡고, 칸끼리 맞춰 보는 검사(교차 필드)가 필요하다.

## 자세히
(Pydantic 2.13.5로 직접 실행해 확인했고, Instructor 문서 "Reask validation" 페이지를 읽었다. Instructor 페이지는 `model_validator`나 교차 필드 검사를 다루지 않고 필드 수준 검증기(`field_validator`, `AfterValidator`, `BeforeValidator`)를 예로 든다.)
- **직접 만든 검증**: 송장 모델에 `@model_validator(mode='after')`를 붙여 ① 줄별 `수량×단가`의 합이 `total`과 같은지 ② `start ≤ end`인지 검사했다.
- **실행 결과**: 정상 입력은 통과. 합계가 900이고 시작일이 종료일보다 늦은 입력에서는 `1 validation error for Invoice … Value error, 합계 불일치: 줄 합 1000 != total 900`이 나왔다. **두 가지 위반이 있어도 첫 `raise`에서 멈춰 오류는 하나만 보고됐다**(날짜 오류는 안 나옴).
- **의미**: 사람이나 LLM에게 되먹임할 때 오류를 하나씩만 알려 주면 재시도가 여러 번 필요해진다. 한 번에 모든 위반을 알리려면 위반 목록을 모아서 한 번에 `raise`하도록 직접 작성한다(일반 원칙).
- **LLM 파이프라인에서의 위치**: 스키마(구조·타입) 통과 → 교차 필드 검증(관계) → 필요하면 [LLM 검증기](#llm-validator)로 의미 판단. 교차 필드 검증은 **코드로 확정적으로 확인 가능**한 규칙에 쓰고, 애매한 규칙에는 쓰지 않는다(일반 원칙).
- **오류 메시지 되먹임(Instructor 문서)**: 검증 실패 시 실패한 응답과 "Please correct the function call; errors encountered:" + 오류 텍스트가 대화에 붙어 모델에 재요청된다. 그러므로 **오류 메시지를 사람이 읽을 수 있게 구체적으로 쓰는 것**이 복구율에 도움이 된다(해석).
- **주의**: Pydantic 기본 오류에는 안내 URL이 붙어 토큰이 늘어난다. Instructor 문서는 `disable_pydantic_error_url()`로 끌 수 있다고 안내한다.

## 그림으로 보기
```mermaid
flowchart LR
  J["모델 출력 JSON"] --> S["스키마 검증: 타입·필수"]
  S --> X["교차 필드 검증: 합계·날짜 관계"]
  X --> L["LLM 검증기: 의미 판단(선택)"]
  X -->|실패| E["오류 메시지 되먹임"]
```
```mermaid
flowchart TD
  F1["줄1 금액"] --> SUM["줄 합"]
  F2["줄2 금액"] --> SUM
  SUM --> C{"합 = total?"}
  T["total"] --> C
```

## 예시
```python
@model_validator(mode="after")
def check(self):
    errs = []
    if sum(l.qty*l.price for l in self.lines) != self.total:
        errs.append("합계 불일치")
    if self.start > self.end:
        errs.append("시작일이 종료일보다 늦음")
    if errs:
        raise ValueError("; ".join(errs))   # 위반을 한 번에 보고
    return self
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스키마 검증 | 필드별 타입·필수 여부 |
| 교차 필드 검증 | 필드 간 관계 |
| [LLM 검증기](#llm-validator) | 코드로 확정하기 어려운 의미 판단 |
| [오류 되먹임](#validation-error-feedback) | 실패 사유를 모델에 돌려주는 재시도 |

## 더 읽을거리
- [Reask validation — Instructor 문서](https://python.useinstructor.com/concepts/reask_validation/) — 재시도·오류 되먹임(직접 읽음)
- [Pydantic 문서 — Validators](https://pydantic.dev/docs/validation/latest/concepts/validators/) — model_validator after 모드는 전체 검증 뒤 실행되며 인스턴스를 반환해야 한다(직접 읽음, 2.13.5로 동작 확인)
