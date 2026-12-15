# 하이드레이션

> **하이드레이션(hydration)**은 서버가 미리 만들어 보낸 **정적 HTML에 리액트가 이벤트 핸들러와 상태를 붙여 상호작용 가능하게 만드는 과정**이다.

## 쉽게 말하면
마네킹(서버가 보낸 HTML)에 전선과 스위치(JS)를 연결해 살아 움직이게 하는 것이다. 겉모습은 처음부터 보이지만, 연결이 끝나야 버튼이 눌린다. 마네킹과 설계도가 다르면 엉뚱한 곳에 전선이 붙는다.

## 자세히
(React 공식 `hydrateRoot` 문서, Next.js 문서 확인)
- **`hydrateRoot(domNode, <App/>)`**: 서버에서 렌더된 HTML을 **그대로 두고** 핸들러·상태를 연결. 보통 시작 시 한 번 호출하며 프레임워크가 대신 호출한다. 서버 렌더가 없는 순수 클라이언트 렌더는 `createRoot`.
- **Next.js의 첫 로드 흐름**: ① HTML로 빠른 **비상호작용 미리보기** 표시 ② RSC Payload로 서버·클라이언트 컴포넌트 트리 맞춤 ③ JS로 **클라이언트 컴포넌트를 하이드레이션**해 상호작용 가능하게.
- **하이드레이션 불일치(mismatch)**: 클라이언트 첫 렌더 결과가 서버 HTML과 **같아야** 한다. 다르면 경고·성능 저하, 최악은 핸들러가 엉뚱한 요소에 붙는다. 흔한 원인(공식 문서):
  - 루트 안의 불필요한 공백·줄바꿈
  - 렌더 중 `typeof window !== 'undefined'` 같은 환경 검사
  - 렌더 중 `window.matchMedia` 등 브라우저 전용 API
  - 서버와 클라이언트가 각자 만든 값(`new Date()`, 타임스탬프)
- **해결**
  1. 렌더를 결정적으로: 같은 데이터를 양쪽에 주고 환경 의존 로직은 렌더 밖으로.
  2. 일부러 다르게 보여야 하면 **2단계 렌더**: 먼저 서버와 같은 것을 그린 뒤 `useEffect`에서 `isClient`를 켜 교체(두 번 렌더하므로 남발 금지). → [useEffect 훅](#react-hooks-useeffect)
  3. 피할 수 없는 한 요소만 `suppressHydrationWarning`(한 단계 깊이만, 불일치한 텍스트를 고쳐 주지는 않음, 탈출구).
- 하이드레이션이 끝나기 전 `root.render`를 호출하면 서버 HTML을 지우고 클라이언트 렌더로 전환한다. 복구 가능한 오류는 `onRecoverableError`로 보고된다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant S as 서버
  participant B as 브라우저
  S-->>B: HTML (정적, 즉시 표시)
  S-->>B: JS 번들
  B->>B: 하이드레이션: 이벤트·상태 연결
  Note over B: 이제 클릭 가능
```
```mermaid
flowchart TD
  A["서버 HTML"] --> C{"클라이언트 첫 렌더와 같은가?"}
  C -->|"같음"| OK["핸들러 정상 연결"]
  C -->|"다름"| W["경고·재렌더·잘못 연결 위험"]
  W --> F["원인: Date, window 검사, 공백"]
```

## 예시
```jsx
// 시간처럼 서버/클라이언트가 달라지는 값
function Clock() {
  const [now, setNow] = useState(null);
  useEffect(() => setNow(new Date().toLocaleTimeString()), []);
  return <p>{now ?? '로딩…'}</p>;   // 첫 렌더는 서버와 동일
}
```
- 문제: `<p>{new Date().toLocaleTimeString()}</p>`는 서버와 브라우저의 시각 차이로 불일치가 난다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 하이드레이션 | 서버 HTML에 상호작용을 붙임 |
| 클라이언트 렌더(`createRoot`) | 빈 껍데기에서 처음부터 그림 |
| SSR | HTML을 서버에서 만드는 일 자체 |
| [RSC 페이로드](#rsc-payload) | 트리 정보를 전달하는 데이터 |
| [use client 지시어](#use-client-directive) | 하이드레이션 대상(클라이언트 컴포넌트)을 정함 |

## 더 읽을거리
- [hydrateRoot (React 공식)](https://react.dev/reference/react-dom/client/hydrateRoot) — 불일치 원인과 해결.
- [Server and Client Components (Next.js)](https://nextjs.org/docs/app/getting-started/server-and-client-components) — 첫 로드 단계.
