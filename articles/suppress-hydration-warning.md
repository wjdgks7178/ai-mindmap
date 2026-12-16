# suppressHydrationWarning

> React가 서버가 만든 HTML과 브라우저의 첫 렌더 결과가 다를 때 내는 **하이드레이션 불일치 경고를 한 요소에서만 끄는 탈출구**. 시각처럼 어쩔 수 없이 달라지는 값에만 쓴다.

## 쉽게 말하면
서버가 보낸 "현재 시각 10:00"을 브라우저가 "10:01"로 다시 계산하면 둘이 다르다고 경고가 뜬다. 시각은 원래 다르니 "이 칸만은 달라도 괜찮다"고 표시해 주는 것이 이 속성이다. 경고만 끌 뿐 틀린 글자를 고쳐 주지는 않는다.

## 자세히
React 문서 `hydrateRoot`(react.dev, 열람 2026-12):
- **하이드레이션 불일치**: 클라이언트 렌더 결과가 서버 렌더와 같아야 한다. 불일치는 버그이며 React가 느리게 복구하거나 **이벤트 핸들러를 엉뚱한 요소에 붙일** 수 있다. 흔한 원인: 서버 HTML 주변의 여분 공백, 렌더 중 `typeof window !== 'undefined'` 검사, 렌더 중 `window.matchMedia` 같은 브라우저 전용 API, 서버·클라이언트가 다른 데이터를 렌더.
- **`suppressHydrationWarning={true}`**: 타임스탬프처럼 피할 수 없는 차이에 요소 단위로 붙인다.
  ```js
  <h1 suppressHydrationWarning={true}>Current Date: {new Date().toLocaleDateString()}</h1>
  ```
- **한계**: ① **한 단계 깊이**에만 적용 ② 탈출구이므로 남용 금지 ③ **경고만 끈다** — 불일치한 텍스트를 React가 고쳐 주지 않는다.
- **대안(두 번 렌더, 문서)**: `isClient` 상태를 `useEffect`에서 true로 바꿔, 첫 렌더는 서버와 같게 하고 하이드레이션 후 두 번째 렌더에서 클라이언트 전용 내용을 보여 준다. 단점: 하이드레이션이 느려지고 느린 연결에서 화면이 깜빡일 수 있다. 문서는 `use(browser())`도 대안으로 언급한다.
- 바이브코딩 팁(제안): AI가 만든 코드에서 경고가 날 때 `suppressHydrationWarning`부터 붙이지 말고 원인(날짜·난수·window 접근)을 먼저 확인.

## 그림으로 보기
```mermaid
flowchart TD
  S["서버 HTML"] --> H["하이드레이션 비교"]
  C["클라이언트 첫 렌더"] --> H
  H -->|"불일치"| W["경고·복구 지연·핸들러 오류"]
```
```mermaid
flowchart LR
  A["불가피한 차이: 시각"] --> SW["suppressHydrationWarning"]
  B["클라이언트 전용 UI"] --> TP["useEffect 두 번 렌더"]
```

## 예시
- 시각 표시 `<time suppressHydrationWarning>`. 난수 ID는 서버에서 만들어 props로 넘긴다.
- 교육 활용: 경고 문구를 읽고 원인을 4가지 중 고르는 디버깅 연습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| suppressHydrationWarning | 경고 끄기(값은 안 고침) |
| 두 번 렌더(isClient) | 불일치를 근본적으로 피함 |
| [하이드레이션](#hydration) | 서버 HTML에 상호작용을 붙이는 과정 |
| `'use client'` | 클라이언트 컴포넌트 선언(불일치 문제와 별개) |

## 더 읽을거리
- [hydrateRoot (React)](https://react.dev/reference/react-dom/client/hydrateRoot) — 불일치·suppressHydrationWarning·대안.
