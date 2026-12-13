# Zod로 입력 검증

> **Zod**는 TypeScript 우선(TypeScript-first) 검증 라이브러리다. 스키마를 한 번 정의해 두면 들어온 데이터를 검사해 거부하거나 타입이 보장된 값으로 바꿔 주고, 같은 스키마에서 TypeScript 타입도 뽑아 쓸 수 있다.

## 쉽게 말하면
공항 보안 검색대에 "허용 물품 목록"을 붙여 두는 것과 같다. 목록과 다른 물건이 오면 통과시키지 않고, 통과한 물건은 목록대로의 모양이라는 보증이 붙는다. 바이브코딩으로 만든 웹앱에서 요청 본문을 이 검색대에 꼭 거치게 하면 이상한 입력이 코드 깊숙이 들어가지 않는다.

## 자세히
(Zod 공식 사이트 zod.dev의 소개와 Basics 페이지를 2026-12-13에 읽었다. 이 시점 문서는 "Zod 4가 안정(stable)이며 최신은 4.6"이라고 한다.)
- **특징(문서)**: 외부 의존성 0, Node.js와 최신 브라우저에서 동작, 코어 번들 약 2KB(gzip), 불변(immutable) API, JSON Schema 변환 내장. TypeScript 5.5 이상과 `tsconfig.json`의 `"strict": true`가 요구 사항이다. 설치는 `npm install zod`.
- **기본 사용**
  ```ts
  import * as z from "zod";
  const Player = z.object({ username: z.string(), xp: z.number() });
  ```
- **`.parse()`**: 검증 후 타입이 강하게 붙은 **깊은 복사본**을 돌려주고, 실패하면 `ZodError`를 던진다. 비동기 refine·transform이 있으면 `.parseAsync()`.
- **`.safeParse()`**: 던지지 않고 결과 객체를 돌려준다. `success`로 분기해 `result.data` 또는 `result.error`를 쓴다(비동기는 `.safeParseAsync()`). 서버 핸들러에서는 이쪽이 오류 응답을 만들기 쉽다.
- **오류 정보**: `ZodError.issues` 배열의 각 항목에 `code`, `path`, `message`가 있다. 예: `{ code: 'invalid_type', path: ['username'], ... }`.
- **타입 추출**: `type Player = z.infer<typeof Player>`. `.transform()`처럼 입력·출력 타입이 다를 때는 `z.input<>`, `z.output<>`.
- **보안 관점(일반 원칙)**: Zod는 **구문·형태 검증**을 해 준다([구문 검증과 의미 검증](#syntactic-vs-semantic-validation)). "이 사용자가 이 주문을 볼 권한이 있나" 같은 의미 검증은 따로 해야 한다. 검증은 반드시 [서버 쪽](#server-side-validation)에서 하고, 클라이언트 검증은 편의일 뿐이다.

## 그림으로 보기
```mermaid
flowchart LR
  R["요청 본문<br/>JSON"] --> Z["Zod 스키마 safeParse"]
  Z -->|"success"| H["핸들러: 타입 보장된 data"]
  Z -->|"실패"| E["400 + issues 반환"]
```
```mermaid
flowchart TD
  S["스키마 한 번 정의"] --> V["런타임 검증"]
  S --> T["z.infer로 타입"]
  S --> J["JSON Schema 변환"]
```

## 예시
```ts
const Signup = z.object({
  email: z.string().email(),
  age: z.number().int().min(13),
});

app.post("/signup", (req, res) => {
  const r = Signup.safeParse(req.body);
  if (!r.success) return res.status(400).json({ issues: r.error.issues });
  // r.data는 { email: string; age: number }
});
```
- AI가 생성한 코드가 `req.body`를 그대로 쓰고 있다면 "모든 입력은 Zod 스키마를 통과시켜라"를 프롬프트 규칙으로 넣는다.
- 교육 소재: 같은 폼에 이상한 값을 넣어 보고 통과/거부를 표로 정리하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [입력 검증](#input-validation) | 원칙 전체. Zod는 그것을 구현하는 도구 중 하나 |
| [구문 검증과 의미 검증](#syntactic-vs-semantic-validation) | Zod는 주로 구문(형태·타입·범위) 쪽 |
| [서버 측 검증](#server-side-validation) | 클라이언트가 아니라 서버에서 해야 한다는 위치 원칙 |
| [입력 정규화](#input-normalization) | 검증 전에 공백·인코딩을 정리하는 단계 |

## 더 읽을거리
- [Zod 공식 문서](https://zod.dev/) — 소개, 버전, 요구 사항(직접 읽음).
- [Zod Basics](https://zod.dev/basics) — parse·safeParse·z.infer·오류 처리(직접 읽음).
