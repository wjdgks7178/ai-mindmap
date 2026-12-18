# 증분 정적 재생성(ISR)

> **미리 만들어 둔 정적 페이지를 서버를 다시 빌드하지 않고 주기적으로(또는 필요할 때) 새 내용으로 갈아 끼우는** Next.js 방식. 방문자에게는 항상 빠른 정적 페이지를 주면서 내용은 최신에 가깝게 유지한다. 핵심은 **오래된 페이지를 먼저 보여 주고 뒤에서 새로 만든다(stale-while-revalidate)**.

## 쉽게 말하면
편의점 진열대의 도시락과 같다. 손님에게는 일단 진열된 도시락을 바로 주고(빠름), 유통기한이 지났으면 뒤에서 새 도시락을 만들어 두었다가 다음 손님부터 새것을 준다. 가게 전체를 새로 짓지 않고 상품만 교체하는 셈이다.

## 자세히
(Next.js 공식 문서 "How to implement ISR"을 2026-12-18에 직접 읽음, 문서 최종 수정 2026-10-14. 이 글은 `cacheComponents`를 쓰지 않는 방식 기준)
- **무엇을 해 주나**: 전체 재빌드 없이 정적 콘텐츠 갱신, 대부분의 요청을 미리 만든 정적 페이지로 처리해 서버 부하 감소, `cache-control` 헤더 자동 추가, 콘텐츠 페이지가 많아도 `next build`가 길어지지 않음.
- **시간 기반 재검증**: `export const revalidate = 60`이면 요청이 올 때 **최대 60초에 한 번** 캐시를 무효화한다. 흐름: ① 빌드 때 `generateStaticParams`가 알려 준 페이지를 미리 렌더 ② 이후 요청은 캐시에서 즉시 응답 ③ 60초가 지난 뒤 **다음 요청에도 오래된 페이지를 그대로 응답** ④ 동시에 뒤에서 새 버전을 생성 ⑤ 생성이 성공하면 그다음 요청부터 새 페이지. 목록에 없던 `/blog/26`이 요청되면 **그 시점에 생성**(기본값, `dynamicParams`로 변경 가능). 존재하지 않으면 404.
- **권장**: 재검증 시간은 1초보다 **1시간처럼 길게**. 정밀함이 필요하면 온디맨드 재검증, 실시간이 필요하면 동적 렌더링.
- **온디맨드 재검증**: `revalidatePath('/posts')`(경로 전체) 또는 `revalidateTag('posts', 'max')`(fetch에 `next: { tags: ['posts'] }`를 붙여 태그 단위). 무효화만 하고 **재생성은 다음 요청 때** 일어난다(App Router).
- **오류 시**: 재검증 중 예외가 나면 **마지막으로 성공한 데이터를 계속 제공**하고 다음 요청에서 재시도.
- **주의사항(문서의 Caveats)**: Node.js 런타임에서만 지원, **정적 내보내기(static export)에서는 불가**, 한 경로의 여러 `fetch` 중 `revalidate`가 가장 짧은 값이 적용, `revalidate: 0`·`no-store`가 있으면 동적 렌더링, **여러 인스턴스**를 띄우면 기본 파일 캐시가 인스턴스별이라 공유 캐시 핸들러가 필요, 응답 헤더 `x-nextjs-cache`로 `HIT`·`STALE`·`MISS`·`REVALIDATED`를 관찰할 수 있다.
- **버전**: Pages Router의 안정 ISR은 v9.5.0, App Router는 v13.0.0에서 도입.

## 그림으로 보기
```mermaid
sequenceDiagram
    participant U as 방문자
    participant C as 캐시된 정적 페이지
    participant S as 서버
    U->>C: 요청 (60초 이내)
    C-->>U: 즉시 응답
    U->>C: 요청 (60초 이후)
    C-->>U: 오래된 페이지 즉시 응답 (STALE)
    C->>S: 백그라운드 재생성
    S-->>C: 새 페이지로 교체
    U->>C: 다음 요청
    C-->>U: 새 페이지 (HIT)
```
```mermaid
flowchart LR
    A["시간 기반<br/>revalidate = 3600"] --> R["페이지 갱신"]
    B["온디맨드<br/>revalidatePath / revalidateTag"] --> R
```

## 예시
```tsx
export const revalidate = 3600            // 1시간마다 갱신
export async function generateStaticParams() { /* 미리 만들 글 목록 */ }
```
- 사내 블로그: 글이 수천 개여도 빌드를 길게 하지 않고, 글 작성 Server Action에서 `revalidatePath('/posts')`로 목록을 갱신.
- 교육 포인트: "정적 vs 동적"의 중간 지대와 캐시 일관성(최신성 vs 속도)의 트레이드오프를 설명하는 예.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ISR | 정적 페이지를 런타임에 점진 갱신 |
| [SSG](#ssg-vs-ssr) | 빌드 때만 생성(갱신하려면 재빌드) |
| SSR | 요청마다 서버에서 생성(항상 최신, 느림) |
| [generateStaticParams](#generate-static-params) | 미리 만들 동적 경로 목록을 알려 주는 함수 |

## 더 읽을거리
- [How to implement ISR (Next.js 문서)](https://nextjs.org/docs/app/guides/incremental-static-regeneration) — 동작 순서, 온디맨드 재검증, 주의사항, 버전 이력을 확인.
