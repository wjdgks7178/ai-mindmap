# Zod 타입 추론(z.infer)

> Zod에서는 **스키마를 한 번만 정의**하면 `z.infer<typeof Schema>`로 그에 맞는 **TypeScript 타입이 자동으로 만들어진다.** 런타임 검증 코드와 정적 타입이 어긋나는 일을 막는다.

## 쉽게 말하면
도면(스키마) 하나에서 **검사표(런타임 검증)**와 **설계 규격서(타입)**를 동시에 뽑아내는 것과 같다. 규격서를 따로 손으로 쓰면 도면과 달라질 수 있지만, 도면에서 자동으로 뽑으면 항상 일치한다.

## 자세히
(Zod 공식 문서 "Basics"를 2026-12-14에 읽었다.)
- **`z.infer`(문서)**: 스키마에서 **정적 TypeScript 타입**을 추출한다.
  ```ts
  const Player = z.object({ username: z.string(), xp: z.number() });
  type Player = z.infer<typeof Player>;   // { username: string; xp: number }
  ```
  같은 이름을 값(스키마)과 타입으로 함께 쓰는 관용이 흔하다.
- **입력과 출력이 다를 때(문서)**: `.transform()` 등으로 입력 타입과 출력 타입이 달라지면 `z.input<>`과 `z.output<>`을 따로 쓴다. 예: 문자열을 받아 숫자로 바꾸는 스키마는 input이 `string`, output이 `number`다. `z.infer`는 출력 타입이다.
- **장점(해석)**: ① 스키마와 타입이 항상 동기화된다. ② API 응답, 폼 입력, **LLM의 구조화 출력**을 검증한 뒤 타입 안전하게 쓸 수 있다. ③ 스키마를 바꾸면 타입 에러가 코드 곳곳에서 변경 지점을 알려 준다.
- **런타임 검증을 대체하지 않음**: TypeScript 타입은 컴파일 때만 있고 실행 중에는 사라진다. 외부 입력은 [parse/safeParse](#safe-parse)로 실제 검증을 해야 타입이 믿을 만해진다.
- **Python의 대응(해석)**: Pydantic의 `BaseModel`은 클래스 하나가 검증과 타입 힌트를 겸한다. 같은 사고방식이다.

## 그림으로 보기
```mermaid
flowchart TD
  S["Zod 스키마 (한 번 정의)"] --> V["런타임 검증 parse/safeParse"]
  S --> T["z.infer → TypeScript 타입"]
  V --> U["검증된 데이터"]
  T --> U
```
```mermaid
flowchart LR
  IN["z.input"] -- "transform" --> OUT["z.output (= z.infer)"]
```

## 예시
```ts
import { z } from "zod";

const Order = z.object({
  id: z.string(),
  total: z.number().positive(),
});
type Order = z.infer<typeof Order>;

function save(o: Order) { /* 타입 안전 */ }
const r = Order.safeParse(await res.json());
if (r.success) save(r.data);
```
- 업무: AI가 만든 API 클라이언트에서 응답 타입을 손으로 쓰는 대신 스키마에서 추론하도록 바꾼다.
- 교육 소재: "한 곳에서 정의하고 여러 곳에서 파생한다(단일 진실 원천)"는 설계 원칙.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `z.infer` | 스키마의 출력 타입 |
| `z.input` | 스키마가 받는 입력 타입 |
| TypeScript 인터페이스 | 컴파일 시에만 존재, 런타임 검증 없음 |
| [safeParse](#safe-parse) | 런타임 검증 방법 |

## 더 읽을거리
- [Zod Basics](https://zod.dev/basics) — z.infer, z.input/z.output(직접 읽음).
