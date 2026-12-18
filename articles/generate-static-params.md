# generateStaticParams

> `/blog/[slug]` 같은 **동적 경로를 빌드 시점에 미리 정적 페이지로 만들 때, 어떤 값들(slug 목록)을 만들지 알려 주는** Next.js App Router 함수. 값의 배열을 돌려주면 그 개수만큼 페이지가 미리 생성된다. Pages Router의 `getStaticPaths`를 대체한다(v13.0.0에서 도입).

## 쉽게 말하면
식당 개업 전에 "오늘 팔 메뉴 목록"을 주방에 알려 주면 미리 요리해 두는 것과 같다. 목록에 없는 주문이 들어오면 그때 만들지(런타임 생성), "없는 메뉴"라고 거절할지(404)는 가게 방침(`dynamicParams`)에 달렸다.

## 자세히
(Next.js 공식 문서 `generateStaticParams`를 2026-12-18에 직접 읽음, 문서 최종 수정 2026-11-12)
- **어디에 쓰나**: `page`, `layout`, Route Handler에서 동적 세그먼트와 함께 사용.
- **반환 형태**: 각 객체가 한 경로를 채운다. `/product/[id]` → `{ id: string }[]`, `/products/[category]/[product]` → `{ category, product }[]`, `/products/[...slug]` → `{ slug: string[] }[]`.
- **빌드 vs 런타임**: 전체 목록을 주면 **전부 빌드 때** 생성. 일부(예: 상위 10개)만 주면 나머지는 **처음 방문 때** 생성. `export const dynamicParams = false`이면 목록 밖 경로는 **404**.
- **전부 런타임에**: 빈 배열 `[]`을 반환하거나 `export const dynamic = 'force-static'`. 문서는 "빈 배열이라도 **반드시 배열을 반환**하라, 아니면 동적 렌더링된다"고 한다. ISR로 런타임 경로를 재검증하려면 이 조건이 필요하다.
- **여러 동적 세그먼트**: 부모가 만든 값마다 자식 `generateStaticParams`가 한 번씩 실행(위에서 아래로). 또는 하위 `page`에서 한꺼번에 둘 다 만드는 아래에서 위 방식. **현재 파일보다 위의 세그먼트는 만들 수 있지만 아래는 불가**(예: `[category]/layout.js`는 `[category]`만).
- **실행 시점**: `next dev`에서는 해당 경로로 이동할 때 호출, `next build`에서는 해당 레이아웃·페이지 생성 **전에** 실행, **ISR 재검증 때는 다시 호출되지 않는다**.
- **중복 요청**: `generate*` 함수·레이아웃·페이지·서버 컴포넌트에서 같은 `fetch`는 자동으로 **메모이제이션**된다.
- **Cache Components를 쓸 때**: 최소 1개 이상의 param을 반환해야 하며 빈 배열은 빌드 오류.

## 그림으로 보기
```mermaid
flowchart TD
    B["next build"] --> G["generateStaticParams 실행<br/>slug 목록 반환"]
    G --> P1["/blog/a 생성"]
    G --> P2["/blog/b 생성"]
    G --> P3["/blog/c 생성"]
    R["목록에 없는 /blog/z 요청"] --> D{"dynamicParams"}
    D -->|"true 기본"| O["요청 시 생성"]
    D -->|"false"| N["404"]
```
```mermaid
flowchart LR
    A["[category] layout<br/>부모 목록"] --> B["[product] page<br/>부모 값마다 실행"]
```

## 예시
```tsx
export async function generateStaticParams() {
  const posts = await fetch('https://.../posts').then(r => r.json())
  return posts.slice(0, 10).map(p => ({ slug: p.slug }))   // 상위 10개만 빌드 때 생성
}
export const dynamicParams = false                         // 나머지는 404
```
- 글이 1만 개인 블로그에서 인기 100개만 빌드 때 만들고 나머지는 첫 방문 때 생성해 빌드 시간을 줄인다.
- 교육 포인트: "미리 만들 것과 나중에 만들 것"을 나누는 사고는 캐시·사전 계산 전반에 통한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| generateStaticParams | 미리 만들 **경로 값 목록**을 제공 |
| dynamicParams | 목록 밖 경로를 런타임에 만들지·404로 할지 결정 |
| [ISR](#isr-revalidation) | 만든 페이지를 나중에 갱신 |
| `getStaticPaths` | Pages Router의 이전 방식 |

## 더 읽을거리
- [generateStaticParams (Next.js 문서)](https://nextjs.org/docs/app/api-reference/functions/generate-static-params) — 반환 형태, 부분 생성, 중첩 세그먼트, 실행 시점을 확인.
