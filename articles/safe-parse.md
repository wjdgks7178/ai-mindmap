# parse와 safeParse

> Zod의 `.parse()`는 **검증에 실패하면 예외(ZodError)를 던지고**, `.safeParse()`는 **예외 없이 성공/실패를 담은 결과 객체**를 돌려준다. AI가 만든 JSON처럼 틀릴 수 있는 입력에는 `safeParse`가 다루기 쉽다.

## 쉽게 말하면
택배를 열어 볼 때 ① 이상하면 **경보를 울리는** 방식(parse)과 ② 이상 여부를 **메모지에 적어 건네주는** 방식(safeParse)의 차이다. 경보 방식은 어딘가가 받아 처리해야 하고, 메모 방식은 내용을 보고 차분히 대응할 수 있다.

## 자세히
(Zod 공식 문서 "Basics"를 2026-12-14에 읽었다.)
- **`.parse()`(문서)**: 유효한 입력의 **강하게 타입 지정된 깊은 복사본**을 반환한다. 실패하면 상세한 `issues`를 담은 **`ZodError`를 던진다.**
- **`.safeParse()`(문서)**: `try/catch`를 피하려고 **`success`와 `data` 또는 `error`를 가진 판별 유니온**을 반환한다.
  ```ts
  const result = Player.safeParse({ username: 42, xp: "100" });
  if (!result.success) {
    result.error;   // ZodError 인스턴스
  } else {
    result.data;    // { username: string; xp: number }
  }
  ```
- **비동기(문서)**: 스키마에 비동기 refinement나 transform이 있으면 `.parse()` 대신 `.parseAsync()`, `.safeParse()` 대신 `.safeParseAsync()`를 쓴다.
- **고르는 기준(제안)**
  | 상황 | 권장 |
  |---|---|
  | 외부 입력(사용자 입력, LLM 출력, API 응답) | `safeParse`로 실패를 정상 흐름에서 처리 |
  | 내부 불변식, 설정 파일 로드(실패 시 즉시 중단이 맞음) | `parse` |
  | 프레임워크가 오류를 대신 잡아 주는 곳 | `parse`도 가능 |
- **LLM 출력 처리(해석)**: 모델이 만든 JSON은 형식이 어긋날 수 있다. `safeParse` 결과가 실패면 `result.error.issues`를 모델에게 돌려주고 **다시 생성하게(재시도)** 하는 루프를 만들 수 있다([구조화 출력](#structured-outputs)).
- **Python의 대응(해석)**: Pydantic은 `model_validate()`가 `ValidationError`를 던진다. 예외 없는 방식이 필요하면 직접 try/except로 감싼다(Pydantic 문서는 이 지도에서 직접 읽지 않았다).

## 그림으로 보기
```mermaid
flowchart TD
  I["입력 (미검증)"] --> P["parse"]
  I --> S["safeParse"]
  P -- "성공" --> D1["타입 있는 데이터"]
  P -- "실패" --> E1["ZodError 예외"]
  S --> R["{success, data | error}"]
```
```mermaid
flowchart LR
  L["LLM JSON 출력"] --> SP["safeParse"]
  SP -- "실패" --> F["오류 내용을 모델에 돌려 재생성"]
  SP -- "성공" --> OK["다음 단계"]
```

## 예시
```ts
const Player = z.object({ username: z.string(), xp: z.number() });
const r = Player.safeParse(JSON.parse(llmText));
if (!r.success) retryWith(r.error.issues);
else save(r.data);
```
- 업무: AI 에이전트의 도구 호출 인자를 검증해 형식이 틀리면 오류 메시지를 되돌려 수정하게 한다.
- 교육 소재: "실패를 예외로 처리하느냐 값으로 처리하느냐"는 프로그래밍 설계 선택.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `parse` | 실패 시 예외. 성공 시 데이터 |
| `safeParse` | 항상 객체 반환. 분기로 처리 |
| `parseAsync` | 비동기 refinement·transform용 |
| [z.infer](#zod-infer) | 스키마에서 타입 얻기 |

## 더 읽을거리
- [Zod Basics](https://zod.dev/basics) — parse, safeParse, 비동기 변형(직접 읽음).
