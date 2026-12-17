# 정적 생성 vs 서버 렌더링

> **정적 생성(SSG)** 은 빌드할 때 미리 HTML을 만들어 두고, **서버 렌더링(SSR)** 은 요청이 올 때마다 서버가 HTML을 만든다. Next.js는 한 앱 안에서 페이지·데이터별로 둘을 섞어 쓸 수 있다.

## 쉽게 말하면
SSG는 도시락(미리 만들어 둠, 빠름, 내용이 고정), SSR은 주문 즉시 조리(항상 신선, 시간이 더 걸림). 대부분의 가게는 인기 메뉴는 도시락으로, 개인 맞춤 메뉴는 즉석으로 섞어 판다.

## 자세히
(Next.js 마이그레이션·서버/클라이언트 컴포넌트 문서, 직접 읽음)
- **Pages Router 방식**: 페이지 파일에서 `getStaticProps`(빌드 시 생성, SSG), `getServerSideProps`(요청마다, SSR), `getStaticPaths`(동적 경로 사전 생성), `revalidate`(주기적 재생성, ISR).
- **App Router 방식**: 서버 컴포넌트에서 `async` 함수 + `fetch()`의 캐시 옵션으로 표현한다.
  - `fetch(url, { cache: 'force-cache' })` → 캐시해 재사용·수동 재검증, `getStaticProps`와 유사.
  - `fetch(url, { cache: 'no-store' })` → 매 요청마다 가져옴, `getServerSideProps`와 유사.
  - `fetch(url, { next: { revalidate: 10 } })` → 캐시하되 최대 10초마다 재검증, `getStaticProps`+`revalidate`와 유사.
  - `generateStaticParams`는 `getStaticPaths` 대체, `dynamicParams`(기본 `true`)는 사전 생성되지 않은 경로를 요청 시 서버에서 생성·캐시(`false`면 404).
  - 요청 데이터는 `cookies()`·`headers()`로 읽는다(서버 컴포넌트에서).
- **문서의 기본값 서술이 서로 달라 보이는 점**: 같은 문서 안에서 "기본 `fetch`는 `no-store`"라는 주석과 "App Router의 `fetch()` 기본이 `force-cache`"라는 문장이 함께 나온다. Next.js 버전에 따라 기본값이 바뀌어 왔으므로, 쓰는 버전의 문서에서 기본 캐시 동작을 직접 확인하고 코드에 `cache` 옵션을 **명시**하는 편이 안전하다(해석).
- **첫 로드의 동작**: 서버가 서버 컴포넌트를 RSC Payload로, 클라이언트 컴포넌트와 함께 HTML로 프리렌더 → 브라우저는 HTML을 먼저 보여 주고, RSC Payload로 트리를 맞추고, JavaScript로 하이드레이션해 상호작용을 붙인다. 이후 탐색은 RSC Payload를 프리패치·캐시.
- **선택 기준(일반 원칙, 해석)**: 로그인과 무관하고 자주 안 바뀌는 페이지(문서·블로그·소개)는 정적, 사용자별·실시간 데이터는 요청 시 렌더링, 둘 사이는 재검증 주기. 순수 정적 호스팅(GitHub Pages)은 SSR을 못 쓴다 → [정적 사이트 vs 서버 앱](#static-vs-server).

## 그림으로 보기
```mermaid
flowchart LR
    B["빌드 시"] --> S["SSG: HTML 미리 생성"]
    R["요청 시"] --> V["SSR: 서버가 HTML 생성"]
    S --> C["CDN에서 즉시 응답"]
    V --> D["요청마다 서버 계산"]
```
```mermaid
flowchart TD
    Q{"데이터가 자주 바뀌나? 사용자별인가?"} -->|"거의 안 바뀜"| SS["정적 (force-cache)"]
    Q -->|"가끔 바뀜"| RV["재검증 (revalidate: N초)"]
    Q -->|"매번 다름·개인화"| SR["서버 렌더링 (no-store)"]
```

## 예시
```jsx
// app/blog/page.js — 60초마다 재검증하는 정적 목록
const posts = await (await fetch('https://.../posts', { next: { revalidate: 60 } })).json()
```
- 교육 포인트: 같은 앱에서 소개 페이지는 정적, 마이페이지는 서버 렌더링으로 나누는 설계 그림 그리기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SSG | 빌드 때 생성, 빠르고 저렴, 최신성은 재배포·재검증 의존 |
| SSR | 요청 때 생성, 항상 신선, 서버 비용·지연 |
| ISR/재검증 | 정적 + 주기적 갱신 |
| CSR | 브라우저에서 JS가 화면 구성 |

## 더 읽을거리
- [Migrating from Pages to the App Router (Next.js)](https://nextjs.org/docs/app/guides/migrating/app-router-migration) — 데이터 가져오기 대응표(직접 읽음).
- [Server and Client Components (Next.js)](https://nextjs.org/docs/app/getting-started/server-and-client-components) — 프리렌더·하이드레이션(직접 읽음).
