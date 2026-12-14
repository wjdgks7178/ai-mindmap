# 서버·클라이언트 컴포넌트

> Next.js App Router에서 컴포넌트는 기본이 **서버 컴포넌트**(서버에서 렌더링)이고, 상호작용이 필요한 부분만 `"use client"`를 붙여 **클라이언트 컴포넌트**로 만든다.

## 쉽게 말하면
식당의 주방(서버)과 홀(클라이언트)이다. 재료 손질·비밀 레시피는 주방에서 끝내고, 손님과 직접 오가는 일(주문 버튼 누르기)만 홀에서 한다. 비밀 레시피(API 키)가 홀에 나가면 안 된다.

## 자세히
Next.js 공식 문서(2026-11-25 갱신판)를 확인했다.
- 기본값: 레이아웃과 페이지는 **서버 컴포넌트**. 데이터를 가져와 서버에서 그리고, 필요하면 결과를 캐시·스트리밍한다.
- **클라이언트 컴포넌트가 필요할 때**: state와 이벤트 핸들러(`onClick`, `onChange`), 생명주기 로직(`useEffect`), 브라우저 전용 API(`localStorage`, `window`), 커스텀 훅.
- **서버 컴포넌트가 필요할 때**: DB·API에서 데이터를 가까이 가져오기, **API 키·토큰 같은 비밀을 노출 없이** 쓰기, 브라우저로 보내는 JavaScript 줄이기, 첫 화면(FCP) 개선과 점진적 스트리밍.
- `"use client"`는 서버/클라이언트 모듈 그래프의 **경계 선언**. 이 파일이 가져오는 것과 직접 렌더링하는 컴포넌트는 클라이언트 번들에 포함된다. 그래서 큰 영역이 아니라 **상호작용 부분만** 표시해 번들을 줄인다(예: 레이아웃은 서버, 검색창만 클라이언트).
- 서버→클라이언트로는 **props**로 데이터를 넘긴다(직렬화 가능해야 함, 필요한 필드만).
- 서버 컴포넌트를 클라이언트 컴포넌트의 `children`으로 끼워 넣을 수 있다(예: Modal 안의 Cart).
- **환경 오염 방지**: `NEXT_PUBLIC_` 접두가 없는 환경 변수는 클라이언트에서 빈 문자열이 된다. 서버 전용 코드엔 `server-only` 패키지를 import하면 클라이언트에서 가져올 때 빌드 오류가 난다.
- 바이브코딩 점검: AI가 만든 코드에서 키가 들어간 함수가 `"use client"` 파일에서 쓰이지 않는지 확인.

## 그림으로 보기
```mermaid
flowchart TD
  P["Page(서버): 데이터 조회·키 사용"] --> L["LikeButton('use client'): 클릭·state"]
  P --> T["정적 요소(서버)"]
```
```mermaid
sequenceDiagram
  participant S as 서버
  participant B as 브라우저
  S->>B: HTML(빠른 미리보기)+RSC 페이로드
  B->>B: JavaScript로 클라이언트 컴포넌트 활성화(hydration)
```

## 예시
```jsx
// app/ui/like-button.js
'use client'
import { useState } from 'react'
export default function LikeButton({ likes }) { /* state·onClick 사용 */ }
```
- 좋아요 버튼만 클라이언트로 두고 게시글 본문은 서버에서 렌더링.

## 헷갈리는 것과 비교
| | 서버 컴포넌트 | 클라이언트 컴포넌트 |
|---|---|---|
| 기본값 | 예 | `"use client"` 필요 |
| state·이벤트 | 불가 | 가능 |
| 비밀(API 키) | 사용 가능 | 노출 위험 |
| 브라우저 API | 불가 | 가능 |
| [웹 프레임워크](#web-frameworks) | 상위 노드 |

## 더 읽을거리
- [Server and Client Components (Next.js Docs)](https://nextjs.org/docs/app/getting-started/server-and-client-components) — 선택 기준과 경계.
