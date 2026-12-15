# useEffect 훅

> `useEffect`는 **화면이 그려진 뒤에 외부 시스템(서버, 타이머, 브라우저 이벤트 등)과 컴포넌트를 동기화**하는 리액트 훅이다. 값 계산이나 클릭 처리에는 쓰지 않는 것이 원칙이다.

## 쉽게 말하면
가게(컴포넌트)가 문을 열면 "전기 켜기·배달 앱 연결"을 하고, 문을 닫거나 설정이 바뀌면 "연결 끊기"를 해야 한다. useEffect는 이 "열 때 하는 일 + 닫을 때 정리하는 일" 한 쌍을 적는 자리다.

## 자세히
(React 공식 문서 `useEffect`, "You Might Not Need an Effect" 확인)
- 형태: `useEffect(setup, dependencies?)`. `setup`은 **정리(cleanup) 함수**를 반환할 수 있다.
- **의존성 배열**에 따른 실행 시점

| 형태 | 실행 |
|---|---|
| `[a, b]` | 처음 + `a` 또는 `b`가 바뀐 커밋 후 |
| `[]` | 처음(마운트) 한 번 |
| 생략 | 매 커밋 후 |
  - 배열엔 Effect가 쓰는 **반응형 값(props·state·컴포넌트 안 변수)을 모두** 적는다. 린터 `react-hooks/exhaustive-deps`가 요구하며, 억제 대신 코드를 고친다.
- **순서**: 의존성이 바뀌면 **옛 cleanup → 새 setup**. 언마운트 시 cleanup 한 번 더. Effect는 서버에서는 실행되지 않는다.
- **개발 모드 Strict Mode**: setup → cleanup → setup이 한 번 더 돈다(`[]`에서도). 이상하게 보이면 cleanup이 불완전하다는 신호다.
- **쓰는 곳**: 채팅 서버 연결, `setInterval`, `window.addEventListener`, 지도 같은 외부 위젯 동기화, 데이터 가져오기(경쟁 상태 방지용 `ignore` 플래그).
- **쓰지 말아야 할 곳**(공식 문서)
  1. 파생 값 → 렌더 중에 계산(`const fullName = first + ' ' + last`). 비싸면 `useMemo`.
  2. 사용자 동작 결과 → **이벤트 핸들러**에서 처리(Effect는 화면에 나타났기 때문에 도는 것).
  3. props 변경 시 상태 초기화 → `key` 사용.
  4. Effect 연쇄, 부모에 알림 → 이벤트에서 함께 처리.
- **빠른 판단**: 사용자가 했다 → 핸들러 / 화면에 나와 있으니 외부와 맞춰야 한다 → Effect / 계산 가능하다 → 렌더 중 계산.
- **함정**: 객체·함수를 렌더 중에 만들어 의존성에 넣으면 매번 재실행, 상태를 바꾸는 Effect가 자기 의존성을 바꾸면 무한 루프(`setCount(c => c + 1)` 업데이터 형태 사용).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant R as 리액트
  participant E as useEffect
  R->>R: 렌더 + 화면 반영
  R->>E: setup 실행 (연결)
  Note over R,E: 의존성 변경
  R->>E: 옛 cleanup (연결 끊기)
  R->>E: 새 setup (다시 연결)
  Note over R,E: 언마운트
  R->>E: cleanup
```
```mermaid
flowchart TD
  Q["이 코드가 왜 실행되어야 하나?"] --> A["사용자가 뭔가 했다"]
  Q --> B["화면에 있어서 외부와 맞춰야 한다"]
  Q --> C["props·state로 계산 가능"]
  A --> A1["이벤트 핸들러"]
  B --> B1["useEffect"]
  C --> C1["렌더 중 계산"]
```

## 예시
```jsx
useEffect(() => {
  const id = setInterval(() => setSec(s => s + 1), 1000);
  return () => clearInterval(id);   // 정리
}, []);
```
```jsx
useEffect(() => {
  let ignore = false;
  fetchBio(person).then(r => { if (!ignore) setBio(r); });
  return () => { ignore = true; };  // 오래된 응답 무시
}, [person]);
```
- AI가 만든 컴포넌트에 `useEffect(() => setFullName(...), [first,last])`가 보이면 파생 값 계산으로 바꾼다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| useEffect | 렌더 후 외부 동기화, cleanup 짝 |
| 이벤트 핸들러 | 사용자 동작에 반응 |
| useMemo | 렌더 중 계산 캐시 |
| `useLayoutEffect` | 페인트 전에 실행(깜빡임 방지용) |
| [컴포넌트·props·state](#react-components-props-state) | 이 훅이 얹히는 기본 개념 |

## 더 읽을거리
- [useEffect (React 공식)](https://react.dev/reference/react/useEffect) — 의존성·cleanup·Strict Mode.
- [You Might Not Need an Effect (React 공식)](https://react.dev/learn/you-might-not-need-an-effect) — Effect를 피할 상황.
