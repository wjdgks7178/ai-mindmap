# use client 지시어

> `'use client'`는 파일 맨 위에 적는 한 줄로, **이 모듈과 여기서 가져오는 것들을 브라우저(클라이언트)용 코드로 묶는 경계선**을 긋는다. 서버 컴포넌트가 기본인 환경(Next.js App Router 등)에서 쓴다.

## 쉽게 말하면
식당의 주방(서버)과 홀(브라우저) 사이에 "여기부터는 손님 구역" 팻말을 세우는 일이다. 팻말을 세운 파일과 그 안에서 쓰는 것들은 모두 손님에게 배달되므로, 팻말은 꼭 필요한 작은 자리에만 세워야 짐이 가볍다.

## 자세히
(React 공식 `'use client'` 문서, Next.js 공식 "Server and Client Components" 확인, Next 문서 갱신일 2026-11-25)
- **위치**: 파일 맨 위, import보다 앞(주석은 가능). 그 모듈과 **import하는 모듈 전체(모듈 의존 트리)**가 클라이언트 코드가 된다. 경계는 **렌더 트리가 아니라 모듈 트리** 기준.
- **필요할 때**: `useState`·`useEffect` 같은 훅, `onClick` 등 이벤트 핸들러, `localStorage`·`window` 같은 브라우저 API, `createContext` 등을 쓰는 라이브러리. UI만 그리거나 서버에서 데이터·비밀 키를 쓰는 건 서버 컴포넌트에 둔다.
- **번들 영향**: 클라이언트 모듈 트리는 **모두 브라우저로 전송**된다(컴포넌트만이 아님). 그래서 `'use client'`는 레이아웃 전체가 아니라 **검색창처럼 상호작용 부분 파일에만** 붙인다(Next 문서의 `Layout`+`Search` 예).
- **이미 클라이언트인 곳에서는 효과 없음**: 클라이언트 모듈 안에서 다른 클라이언트 모듈을 import할 땐 영향 없고, 클라이언트 컴포넌트가 import한 파일은 지시어가 없어도 클라이언트로 동작.
- **서버 컴포넌트를 children으로**: 클라이언트 컴포넌트는 `children`·JSX props로 받은 서버 컴포넌트를 렌더할 수 있다(서버에서 미리 렌더). `Modal`(클라이언트) 안의 `Cart`(서버) 패턴.
- **props는 직렬화 가능해야 함**: 문자열·숫자·불리언·배열·Map/Set·Date·Promise·평범한 객체·서버 함수는 OK. 일반 함수·클래스·클래스 인스턴스·등록 안 된 Symbol은 오류. Next 문서 팁: `post` 전체 대신 `post.likes`처럼 **필요한 필드만** 내려보낸다.
- **컨텍스트 제공자**: 서버 컴포넌트에선 context를 못 쓰므로 `'use client'` 제공자(`ThemeProvider`)를 만들어 `children`을 감싼다. 가능한 한 트리 깊은 곳에 둔다.
- **서드파티**: 지시어가 없는 클라이언트 전용 라이브러리는 직접 만든 `'use client'` 래퍼 파일로 감싼다.

## 그림으로 보기
```mermaid
flowchart TD
  L["layout (서버)"] --> Lo["Logo (서버)"]
  L --> S["Search 'use client' (경계)"]
  S --> H["useState 등 + import한 모듈 전부 브라우저 번들"]
  L --> M["main children (서버)"]
```
```mermaid
sequenceDiagram
  participant S as 서버
  participant B as 브라우저
  S->>S: 서버 컴포넌트 렌더 → RSC Payload
  S-->>B: HTML + Payload + 클라이언트 JS
  B->>B: 하이드레이션으로 클라이언트 컴포넌트 활성화
```

## 예시
```jsx
// app/ui/like-button.jsx
'use client'
import { useState } from 'react'
export default function LikeButton({ likes }) {
  const [n, setN] = useState(likes)
  return <button onClick={() => setN(n + 1)}>{n}</button>
}
```
- 서버 컴포넌트 `page.jsx`가 `<LikeButton likes={post.likes} />`로 필요한 숫자만 내려보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `'use client'` | 클라이언트 모듈 경계 선언 |
| `'use server'` | 서버 함수(Server Functions) 표시, 이름이 비슷하지만 "서버 컴포넌트 지정"이 아님 |
| 서버 컴포넌트 | 기본값, 번들에 안 실림 |
| [server-only 패키지](#server-only-package) | 반대 방향의 보호 장치 |
| [서버 vs 클라이언트 컴포넌트](#server-vs-client-components) | 상위 개념 |

## 더 읽을거리
- [`'use client'` (React 공식)](https://react.dev/reference/rsc/use-client) — 경계·직렬화.
- [Server and Client Components (Next.js)](https://nextjs.org/docs/app/getting-started/server-and-client-components) — 번들 줄이기·제공자 패턴.
