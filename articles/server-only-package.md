# server-only 패키지

> `server-only`는 **서버에서만 써야 하는 모듈**(DB 접근, 비밀 키 사용)이 실수로 클라이언트 코드에서 import되면 **빌드 단계에서 오류**를 내 주는 작은 보호 장치다. 짝으로 `client-only`도 있다.

## 쉽게 말하면
주방 전용 출입문에 "직원 외 출입 금지" 잠금장치를 다는 것이다. 손님 구역 직원이 실수로 들어가려 하면 문이 열리기 전에 경보가 울려 사고를 막는다.

## 자세히
(Next.js 공식 "Server and Client Components"의 "Preventing environment poisoning" 절 확인)
- **문제(환경 오염)**: JS 모듈은 서버·클라이언트 양쪽에서 import될 수 있다. `process.env.API_KEY`를 쓰는 `getData()`를 클라이언트가 import하면 위험하다.
- **Next.js의 기본 방어**: `NEXT_PUBLIC_` 접두사가 없는 환경 변수는 클라이언트 번들에서 **빈 문자열로 치환**된다. 키는 노출되지 않지만 함수는 조용히 **오동작**한다.
- **`server-only`**: 서버 전용 파일 맨 위에 `import 'server-only'`를 넣으면, 클라이언트 컴포넌트가 이를 import할 때 **빌드 시점 오류**가 난다. 반대로 `window`를 쓰는 코드에는 `client-only`.
- **설치는 선택**: Next.js는 이 import를 내부에서 처리해 더 명확한 오류 메시지를 준다(npm 패키지 내용은 쓰지 않음). 린트가 불필요한 의존성을 지적하면 `npm install server-only`.
- **함께 쓰는 원칙**: 비밀은 `NEXT_PUBLIC_` 없이, DB·키를 쓰는 함수는 별도 파일로 분리해 `server-only`를 붙이고, 클라이언트에는 필요한 필드만 props로 보낸다([use client 지시어](#use-client-directive)의 직렬화 규칙).
- 한계: 이 장치는 **빌드 시 import 경로**를 막을 뿐, 이미 서버에서 클라이언트로 내려보낸 props 속 비밀까지 지켜 주진 않는다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
  D["lib/data.js: import 'server-only'"] --> SC["서버 컴포넌트: import OK"]
  D --> CC["클라이언트 컴포넌트: import 시도"]
  CC --> E["빌드 오류로 차단"]
```
```mermaid
flowchart TD
  K["API_KEY (NEXT_PUBLIC_ 없음)"] --> B["클라이언트 번들에서 빈 문자열"]
  B --> M["함수가 조용히 실패"]
  M --> SO["server-only로 import 자체를 막아 조기 발견"]
```

## 예시
```js
// lib/data.js
import 'server-only'

export async function getData() {
  const res = await fetch('https://external-service.com/data', {
    headers: { authorization: process.env.API_KEY },
  })
  return res.json()
}
```
- AI가 만든 앱에서 DB 클라이언트·결제 키를 쓰는 파일 위에 한 줄을 넣어 두면 나중에 `'use client'` 파일이 가져와도 빌드가 막는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `server-only` | 서버 전용 모듈 표시, 클라이언트 import 시 빌드 오류 |
| `client-only` | 브라우저 전용 코드 표시 |
| `NEXT_PUBLIC_` | 클라이언트에 노출을 **허용**하는 환경 변수 표시 |
| [use client 지시어](#use-client-directive) | 클라이언트 경계를 긋는 반대 도구 |

## 더 읽을거리
- [Server and Client Components (Next.js)](https://nextjs.org/docs/app/getting-started/server-and-client-components) — 환경 오염 방지 절.
