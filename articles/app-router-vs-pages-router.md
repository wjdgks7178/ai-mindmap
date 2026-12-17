# App Router vs Pages Router

> Next.js에는 라우팅 방식이 두 가지 있다. **Pages Router**(`pages/` 폴더, 옛 방식)와 **App Router**(`app/` 폴더, Next.js 13에서 도입, 서버 컴포넌트 기반). 한 프로젝트 안에서 함께 쓸 수 있다.

## 쉽게 말하면
같은 건물에 옛 출입구와 새 출입구가 모두 있는 것이다. AI가 만들어 주는 최신 코드는 대개 새 출입구(`app/`)를 쓰지만, 인터넷의 옛 튜토리얼은 옛 출입구(`pages/`)를 쓴다. 파일이 어느 폴더에 있는지부터 보면 어느 방식인지 안다.

## 자세히
(Next.js 공식 마이그레이션 문서, 2026-10-20 갱신판 직접 읽음)
- **도입**: Next.js 13에서 App Router 도입, `app` 디렉터리는 `pages`와 **공존**하도록 설계되어 페이지 단위로 점진 이전한다. 업그레이드가 App Router 사용을 강제하지 않는다. 이 이전 가이드는 Next.js 13.4 이상을 요구한다.
- **파일 규칙 대응**
  | Pages Router | App Router |
  |---|---|
  | `pages/index.js`, `pages/about.js`, `pages/blog/[slug].js` | `app/page.js`, `app/about/page.js`, `app/blog/[slug]/page.js` |
  | `_app.js` + `_document.js` | `app/layout.js`(루트 레이아웃, `<html>`·`<body>` 직접 정의) |
  | `_error.js`, `404.js` | `error.js`, `not-found.js` |
  | `pages/api/*` API Routes | `route.js` Route Handler |
  | `next/head` | 내장 메타데이터 API(`metadata` 내보내기) |
  | `getStaticPaths` | `generateStaticParams` |
  | `next/router`의 `useRouter` | `next/navigation`의 `useRouter`·`usePathname`·`useSearchParams`(Client Component에서만) |
- **컴포넌트 기본값이 다르다**: `app`의 페이지는 기본이 **서버 컴포넌트**(Pages Router의 페이지는 클라이언트 컴포넌트에 해당). 상태·이벤트·브라우저 API가 필요하면 파일 맨 위에 `'use client'`를 쓴다. `'use client'` 파일이 임포트하는 것들은 클라이언트 번들에 들어간다.
- **데이터 가져오기**: `getServerSideProps`/`getStaticProps`/`getInitialProps` 대신 서버 컴포넌트에서 `async` 함수와 `fetch()`를 직접 쓴다 → [정적 생성 vs 서버 렌더링](#ssg-vs-ssr).
- **중첩 레이아웃**: `layout.js`로 여러 경로가 공유하는 UI를 네이티브로 지원(옛 `getLayout` 패턴 대체).
- **혼용 시 주의**: 두 라우터 사이 이동은 **하드 내비게이션**이고 `next/link` 자동 프리패치가 라우터를 넘어 동작하지 않는다. 전역 스타일도 `app/layout.js`의 것은 `pages/*`에 적용되지 않는다.
- **AI 코딩 팁(해석)**: AI에게 "App Router 기준으로 작성"이라고 명시하고, 생성된 코드에서 `getServerSideProps`·`next/router`가 보이면 옛 방식이 섞인 신호다.

## 그림으로 보기
```mermaid
flowchart LR
    P["pages/ 폴더<br/>Pages Router"] --- C["공존 가능"]
    A["app/ 폴더<br/>App Router"] --- C
    A --> S["서버 컴포넌트 기본<br/>layout.js·page.js"]
    P --> G["getServerSideProps<br/>_app.js"]
```
```mermaid
flowchart TD
    R["요청 /dashboard"] --> L["app/layout.js (서버)"]
    L --> L2["app/dashboard/layout.js"]
    L2 --> PG["app/dashboard/page.js (서버)"]
    PG --> CC["'use client' 컴포넌트: 상호작용"]
```

## 예시
- 바이브코딩으로 만든 대시보드에서 `app/dashboard/page.js`가 DB를 직접 조회(서버 컴포넌트)하고, `app/ui/like-button.js`는 `'use client'`로 클릭 상태를 관리.
- 교육 포인트: "폴더 위치로 방식을 구분한다"와 "서버에서 비밀 키를 안전하게 쓸 수 있다"를 보여 주기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Pages Router | `pages/`, 페이지는 클라이언트 컴포넌트 기반, getServerSideProps |
| App Router | `app/`, 서버 컴포넌트 기본, 중첩 레이아웃·async 컴포넌트 |
| [서버 컴포넌트](#server-vs-client-components) | 서버에서만 실행, JS 번들 감소 |
| [웹 프레임워크](#web-frameworks) | React와 Next.js의 관계 전반 |

## 더 읽을거리
- [Migrating from Pages to the App Router (Next.js)](https://nextjs.org/docs/app/guides/migrating/app-router-migration) — 대응표와 단계(직접 읽음).
- [Server and Client Components (Next.js)](https://nextjs.org/docs/app/getting-started/server-and-client-components) — 사용 기준(직접 읽음).
