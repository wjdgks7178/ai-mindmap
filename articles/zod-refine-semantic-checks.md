# refine으로 규칙 추가

> Zod 스키마에서 **기본 타입 검사로는 표현 못 하는 비즈니스 규칙**(비밀번호 일치, 날짜 순서 등)을 `.refine()`으로 얹는 방법. 통과하려면 참, 실패하려면 거짓을 돌려준다.

## 쉽게 말하면
양식 검사에서 "이름 칸이 비어 있지 않은가"는 기본 검사지만, "비밀번호와 확인 칸이 같은가"는 별도 규칙이 필요하다. refine은 그 규칙을 한 줄로 붙이는 도구다.

## 자세히
Zod 문서 API 페이지(zod.dev, 열람 2026-12):
- **`.refine(fn, {error, path})`**: 내장 검사가 없는 사용자 정의 검증. 함수가 **참 같은 값이면 통과**, 거짓이면 실패. 문서: "refinement 함수는 절대 throw하지 말 것". `error`로 메시지, `path`로 이슈를 붙일 필드를 지정.
  ```ts
  const Signup = z.object({ password: z.string(), confirm: z.string() })
    .refine(d => d.password === d.confirm, { error: "Passwords must match", path: ["confirm"] });
  ```
- **교차 필드 검사**: 부모 객체에 refine을 걸어 필드끼리 비교.
- **`.superRefine((val, ctx) => ...)`**: `ctx.addIssue()`로 **여러 이슈**를 서로 다른 코드로 추가(예: 태그가 3개 초과, 중복 금지).
- **refine vs transform**: refine은 값을 **검사만** 하고 바꾸지 않는다. transform은 파싱 결과를 바꾸며 한 방향이다.
- **동작 제어**: `abort: true`는 첫 실패(비계속형)에서 중단. 기본은 모든 실패를 보고. `when`은 refine 실행 조건 — 기본적으로 앞선 비계속형 이슈가 있으면 refine을 건너뛰므로, 의존 필드가 유효할 때만 교차 검사를 돌리려면 `when`으로 `pick().safeParse()` 성공 여부를 확인.
- **AI 앱과 연결(제안)**: LLM이 만든 JSON을 받을 때 "시작일 ≤ 종료일", "합계 = 항목 합" 같은 의미 규칙을 refine으로 검증하고, 실패 메시지를 모델에 되돌려 수정시킨다([루프 속 검증기](#verifier-in-loop)).

## 그림으로 보기
```mermaid
flowchart LR
  I["입력"] --> T["타입 검사(z.string 등)"]
  T --> R[".refine 비즈니스 규칙"]
  R -->|통과| OK["유효"]
  R -->|실패| E["이슈 + path"]
```
```mermaid
flowchart TD
  A["refine: 검사만"] --- B["transform: 값 변환"]
```

## 예시
- 예약 폼: `.refine(d => d.end > d.start, { error: "종료일이 시작일보다 늦어야 함", path: ["end"] })`.
- 교육 활용: 같은 폼에 기본 검사만/refine 추가를 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| refine | 규칙 하나 추가(참/거짓) |
| superRefine | 여러 이슈를 직접 추가 |
| transform | 값 변환 |
| [Zod 입력 검증](#zod-input-validation) | 스키마로 입력 검증하는 상위 주제 |

## 더 읽을거리
- [Zod: API (refinements)](https://zod.dev/api) — refine·superRefine·when.
