# RSC 페이로드

> **RSC 페이로드(React Server Component Payload)**는 서버 컴포넌트를 서버에서 렌더한 결과를 **작게 직렬화한 데이터**다. 브라우저의 리액트가 이것으로 화면 트리를 맞춘다. HTML과는 다른 별도 전송물이다.

## 쉽게 말하면
조립 가구를 보낼 때 완성품 사진(HTML)과 함께 보내는 **조립 설명서**와 같다. "여기엔 서버가 만든 결과가 들어가고, 이 자리엔 직접 움직이는 부품(클라이언트 컴포넌트)을 이 파일로 끼워라"가 적혀 있다.

## 자세히
(Next.js 공식 Glossary(갱신 2026-10-01)와 "Server and Client Components", React 공식 Server Components 문서 확인)
- **담기는 것**(Next.js): ① 서버 컴포넌트의 **렌더 결과** ② 클라이언트 컴포넌트가 들어갈 **자리 표시와 해당 JS 파일 참조** ③ 서버→클라이언트로 넘긴 **props**. Glossary는 이를 compact binary representation이라 설명하고, "Server and Client Components" 문서는 serialized representation이라고 쓴다.
- **첫 로드 흐름**: 서버가 서버 컴포넌트를 RSC Payload로 렌더 → 이것과 클라이언트 컴포넌트로 **HTML을 사전 렌더**. 브라우저는 ① HTML로 빠른 미리보기 ② **RSC Payload로 두 트리를 대조** ③ JS로 클라이언트 컴포넌트를 [하이드레이션](#hydration).
- **이후 이동(내비게이션)**: RSC Payload를 **미리 가져와 캐시**해 즉시 이동. 클라이언트 컴포넌트는 서버 HTML 없이 브라우저에서 렌더. 브라우저 메모리의 **클라이언트 캐시**에 방문·프리페치한 경로의 페이로드가 저장되며 새로고침하면 비워진다.
- **props 전달 시 주의**: props는 페이로드에 직렬화되어 HTML에도 인라인된다. 그래서 `post` 전체가 아니라 필요한 필드(`post.likes`)만 내려보낸다([use client 지시어](#use-client-directive)).
- **React 설명**: 서버 컴포넌트는 번들링 전에 별도 환경에서 빌드 시점 또는 요청마다 렌더되어, 클라이언트는 **렌더된 결과**만 받는다(코드 아님). 그래서 무거운 라이브러리가 번들에 안 실린다.
- 프리렌더 결과는 HTML + RSC Payload 쌍으로 CDN에 캐시될 수 있다(Glossary의 Prerendering).

## 그림으로 보기
```mermaid
flowchart LR
  SC["서버 컴포넌트 렌더"] --> P["RSC Payload"]
  P --> H["HTML 사전 렌더 (+클라이언트 컴포넌트)"]
  H --> B["브라우저: 빠른 미리보기"]
  P --> B2["브라우저: 트리 대조"]
  B2 --> HY["JS로 하이드레이션"]
```
```mermaid
flowchart TD
  PL["RSC Payload 내용"] --> A["서버 컴포넌트 렌더 결과"]
  PL --> B["클라이언트 컴포넌트 자리 + JS 참조"]
  PL --> C["서버→클라이언트 props"]
```

## 예시
- 브라우저 개발자 도구 Network 탭에서 페이지 이동 시 RSC 요청 응답이 보인다. 본문에 서버 컴포넌트가 만든 결과와 클라이언트 컴포넌트 참조가 섞여 있다(형식 세부는 버전에 따라 다르며 이 글은 확인하지 않음).
- 서버 컴포넌트가 `db.notes.getAll()`을 직접 실행해도, 브라우저가 받는 것은 DB 코드가 아니라 렌더된 결과다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| HTML | 첫 화면 미리보기용 마크업 |
| RSC Payload | 서버·클라이언트 트리를 맞추고 이동 시 갱신에 쓰는 데이터 |
| JSON API 응답 | 앱이 직접 정한 데이터, 페이로드는 React가 관리 |
| [하이드레이션](#hydration) | 페이로드·JS로 상호작용을 붙이는 단계 |

## 더 읽을거리
- [Next.js Glossary](https://nextjs.org/docs/app/glossary) — RSC Payload·Prerendering·Client Cache 정의.
- [Server and Client Components (Next.js)](https://nextjs.org/docs/app/getting-started/server-and-client-components) — 첫 로드와 이동 흐름.
- [Server Components (React 공식)](https://react.dev/reference/rsc/server-components) — 빌드·요청 시 렌더, 이점.
