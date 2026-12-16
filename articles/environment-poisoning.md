# 환경 오염

> 서버 전용 코드(비밀 키 등)가 **실수로 클라이언트(브라우저) 번들로 흘러 들어가는 사고**. Next.js는 이를 막는 방법을 문서화한다.

## 쉽게 말하면
회사 금고 열쇠 보관 서류를 고객에게 나눠 주는 안내 책자에 끼워 보내는 실수다. 같은 파일을 서버와 브라우저가 둘 다 불러올 수 있으면 생길 수 있다.

## 자세히
Next.js *Server and Client Components*(열람 2026-12):
- 자바스크립트 모듈은 서버·클라이언트 컴포넌트 모듈 사이에서 **공유될 수 있어** 서버 전용 코드를 클라이언트가 실수로 가져올 수 있다. 예: `process.env.API_KEY`를 쓰는 `getData()`.
- **환경 변수 규칙**: Next.js에서는 **`NEXT_PUBLIC_` 접두사가 붙은 환경 변수만** 클라이언트 번들에 포함된다. 접두사 없는 변수는 **빈 문자열**로 치환되므로, 클라이언트에서 실행해도 기대대로 동작하지 않는다(키가 새지는 않지만 오작동).
- **방어**: 서버 전용 코드가 든 파일 맨 위에 `import 'server-only'`를 넣으면, 클라이언트 컴포넌트에서 그 모듈을 가져올 때 **빌드 시점 오류**가 난다. 반대쪽은 `client-only`(예: `window` 접근 코드).
- 설치는 선택: Next.js가 `server-only`·`client-only` import를 내부 처리해 더 분명한 오류 메시지를 준다. 린트가 불필요한 의존성을 지적하면 설치.
- 주의: `NEXT_PUBLIC_`을 붙이면 **누구나 볼 수 있는 값**이 된다. 비밀 키에 절대 붙이지 않는다. 이 글은 문서의 내용 정리이며 모든 번들러·프레임워크에 같지 않다.

## 그림으로 보기
```mermaid
flowchart TD
  S["lib/data.ts<br/>API_KEY 사용"] --> I{"클라이언트가 import?"}
  I -->|"server-only 있음"| B["빌드 오류로 차단"]
  I -->|"없음"| R["NEXT_PUBLIC_ 아닌 변수는 빈 문자열<br/>오작동·위험"]
```
```mermaid
flowchart LR
  P["NEXT_PUBLIC_*"] --> C["브라우저 번들 포함"]
  Q["그 외 변수"] --> V["서버에서만"]
```

## 예시
```js
import 'server-only'
export async function getData() { /* process.env.API_KEY 사용 */ }
```
- 바이브코딩 점검: AI가 만든 코드에서 `NEXT_PUBLIC_` 접두사가 비밀 키에 붙었는지 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 환경 오염 | 서버 코드가 클라이언트로 샘 |
| `server-only` | 방지 도구(빌드 오류) |
| `NEXT_PUBLIC_` | 의도적으로 공개하는 변수 표시 |
| [프런트에 박힌 client_secret](#client-secret-in-frontend) | 비밀이 앱 코드에 노출되는 같은 계열 문제 |

## 더 읽을거리
- [Server and Client Components (Next.js)](https://nextjs.org/docs/app/getting-started/server-and-client-components) — Preventing environment poisoning.
