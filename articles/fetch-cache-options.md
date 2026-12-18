# fetch 캐시 옵션

> Next.js는 웹 표준 `fetch()`를 확장해서, **서버에서 부르는 `fetch` 하나하나가 자기 캐시·재검증 규칙을 가지게** 한다. 핵심 옵션은 `cache`(`force-cache` | `no-store`), `next.revalidate`(초), `next.tags`(태그)이다. 현재 문서 기준으로 **캐시는 옵트인**이다.

## 쉽게 말하면
도서관 대출 규칙표와 같다. "이 책은 영구 비치(`force-cache`)", "이 책은 매번 새로 받아 오기(`no-store`)", "이 책은 1시간마다 새 판 확인(`revalidate: 3600`)", "이 책은 '신간' 라벨을 붙여 라벨 단위로 일괄 교체(`tags`)"처럼 책마다 정한다.

## 자세히
(Next.js 공식 문서 `fetch` API 레퍼런스를 2026-12-18에 직접 읽음, 문서 최종 수정 2026-08-18)
- **`options.cache`의 의미**: 브라우저의 HTTP 캐시가 아니라 **서버 측 프레임워크 영구 캐시**와의 상호작용을 뜻한다.
  - **기본(`auto no cache`)**: 개발 중에는 요청마다 가져오고, `next build` 때는 라우트가 정적 프리렌더되므로 **한 번** 가져온다. 라우트에서 요청 시점 API(`cookies()` 등)가 감지되면 요청마다 가져온다.
  - **`no-store`**: 요청 시점 API가 없어도 **항상** 원본에서 가져온다.
  - **`force-cache`**: 서버 캐시에서 일치하는 요청(URL·메서드·헤더·본문이 같아야 일치)을 찾아, 신선하면 반환, 없거나 오래됐으면 원본에서 받아 캐시를 갱신(**200 응답만 저장**).
  - **옵트인**: 캐시를 원하면 `cache: 'force-cache'`를 명시한다. `POST`나 `authorization`·`cookie` 헤더가 있는 요청도 캐시할 수 있으니 주의. 초안 모드(Draft Mode)는 캐시를 완전히 우회.
- **`next.revalidate`**: `false`(무기한, `Infinity`와 같음), `0`(캐시 안 함), 숫자(최대 n초). 한 `fetch`의 값이 라우트 기본값보다 짧으면 **라우트 전체의 재검증 간격이 줄어든다.** 같은 URL의 요청이 다른 값을 가지면 **낮은 값**이 적용. `{revalidate: 3600, cache: 'no-store'}`처럼 **충돌하는 조합은 둘 다 무시**되고 개발 모드에서 경고.
- **`next.tags`**: 캐시 태그를 달고 `revalidateTag`로 온디맨드 무효화. 태그 길이 최대 256자, 항목 최대 128개.
- **메모이제이션**: 같은 URL·옵션의 `GET` fetch는 **한 번의 서버 렌더 중** 자동으로 하나로 합쳐진다(컴포넌트·레이아웃·페이지·`generateStaticParams` 간 공유). 영구 캐시와 별개이며 렌더 한 번 동안만 유지. `AbortController` 신호를 주면 옵트아웃. Route Handler에서는 적용되지 않는다.
- **개발 환경 함정**: HMR 캐시 때문에 `no-store`여도 HMR 새로고침 사이에는 신선한 데이터가 안 보일 수 있다(이동·전체 새로고침 시 초기화). `cache-control: no-cache` 요청(강력 새로고침)에서는 옵션이 무시된다.
- **버전**: `fetch` 확장은 v13.0.0에서 도입. 기본값 정책은 버전별로 달랐으므로(캐시가 기본이던 시기 있음) 이전 글을 따라 할 때는 버전을 확인한다(이 문서의 버전 이력 표에는 기본값 변경이 적혀 있지 않았다).

## 그림으로 보기
```mermaid
flowchart TD
    F["fetch(url, options)"] --> C{"cache 옵션"}
    C -->|"force-cache"| H{"서버 캐시에 신선한 일치?"}
    H -->|"예"| R1["캐시 반환"]
    H -->|"아니오"| O1["원본 요청 후 200이면 저장"]
    C -->|"no-store"| O2["항상 원본 요청"]
    C -->|"기본 auto no cache"| B["빌드 때 1회 또는 요청 시점 API 있으면 매 요청"]
```
```mermaid
flowchart LR
    T["next.tags: posts"] --> V["revalidateTag('posts')"]
    V --> U["태그 달린 캐시 모두 무효화"]
```

## 예시
```ts
await fetch(url, { cache: 'force-cache' })                  // 캐시 사용
await fetch(url, { next: { revalidate: 3600 } })            // 1시간 재검증
await fetch(url, { next: { tags: ['posts'] } })             // 태그로 무효화
```
- 상품 목록은 `revalidate: 600`, 결제 상태 조회는 `no-store`로 나눠 쓰기.
- 교육 포인트: 캐시는 "얼마나 최신이어야 하나"의 비즈니스 결정이다(속도·비용 vs 신선도).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 영구 캐시(`force-cache`) | 요청 사이에 유지, 서버에 저장 |
| 메모이제이션 | 한 번의 렌더 안에서만 중복 요청 제거 |
| [ISR](#isr-revalidation) | 페이지 단위로 재생성(fetch 설정이 간격에 영향) |
| 브라우저 HTTP 캐시 | 클라이언트 측. Next의 `cache` 옵션과는 다른 층 |

## 더 읽을거리
- [fetch (Next.js 문서)](https://nextjs.org/docs/app/api-reference/functions/fetch) — `cache`·`revalidate`·`tags` 의미, 메모이제이션, 개발 환경 주의를 확인.
