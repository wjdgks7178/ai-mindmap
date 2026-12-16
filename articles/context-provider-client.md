# 클라이언트 컨텍스트 제공자 패턴

> React 컨텍스트는 서버 컴포넌트에서 쓸 수 없으므로, **`'use client'`를 붙인 제공자 컴포넌트가 `children`을 받아 감싸고**, 서버 레이아웃이 그 제공자를 불러 쓰는 패턴.

## 쉽게 말하면
방송실(제공자)이 건물 전체에 음악(전역 상태)을 틀려면 방송실 자체는 건물 안(클라이언트)에 있어야 한다. 서버는 방송실을 건물에 설치만 하고, 각 방(자식)은 알아서 음악을 듣는다.

## 자세히
Next.js *Server and Client Components*(열람 2026-12):
- "React 컨텍스트는 서버 컴포넌트에서 지원되지 않는다." 컨텍스트를 쓰려면 **`children`을 받는 클라이언트 컴포넌트**를 만든다:
```tsx
'use client'
import { createContext } from 'react'
export const ThemeContext = createContext({})
export default function ThemeProvider({ children }: { children: React.ReactNode }) {
  return <ThemeContext.Provider value="dark">{children}</ThemeContext.Provider>
}
```
- 그 후 서버 컴포넌트인 `layout`에서 `<ThemeProvider>{children}</ThemeProvider>`로 감싼다. 앱 전체의 클라이언트 컴포넌트가 컨텍스트를 사용할 수 있다.
- **깊게 두기**: 제공자를 가능한 한 **트리 깊은 곳**에 둔다. 문서는 `<html>` 전체가 아니라 `{children}`만 감싸라고 한다 — 서버 컴포넌트의 정적 부분을 Next.js가 더 잘 최적화한다.
- 서버에서 가져온 데이터를 컨텍스트로 넘기고 `use()`로 읽는 방법은 별도 가이드(SPA 가이드)에 있다(이 글에서 열지 않음).
- 이 패턴이 되는 이유: 제공자는 클라이언트 경계이고, `children`으로 들어온 서버 컴포넌트는 **서버에서 먼저 렌더되어 결과가 전달**된다(문서의 "섞어 쓰기").

## 그림으로 보기
```mermaid
flowchart TD
  L["서버 layout"] --> P["ThemeProvider<br/>'use client'"]
  P --> C["children: 서버·클라이언트 컴포넌트"]
```
```mermaid
flowchart LR
  X["서버 컴포넌트에서 createContext"] --> E["오류"]
  Y["클라이언트 제공자 + children"] --> OK["동작"]
```

## 예시
- 다크 모드·로그인 상태·장바구니 같은 전역 상태 제공자를 `app/providers.tsx`에 만들고 `layout.tsx`에서 `{children}`만 감싼다.
- 교육 활용: 바이브코딩 앱에서 "전역 상태는 클라이언트 제공자로"를 가르치는 규칙.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 클라이언트 컨텍스트 제공자 | 서버 레이아웃에서 쓰는 감싸기 패턴 |
| [use client 지시어](#use-client-directive) | 클라이언트 경계 선언 |
| 상태 관리 라이브러리 | Redux 등(제공자 사용은 비슷) |
| [직렬화 가능한 props](#serializable-props) | 서버→클라이언트 전달 조건 |

## 더 읽을거리
- [Server and Client Components (Next.js)](https://nextjs.org/docs/app/getting-started/server-and-client-components) — Context providers 절.
