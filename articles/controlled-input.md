# 제어 컴포넌트 입력

> **제어 입력(controlled input)**은 입력창이 보여 주는 값을 **리액트 state가 결정**하는 방식이다. `value`와 `onChange`를 짝으로 써서, 글자가 바뀔 때마다 state를 갱신한다.

## 쉽게 말하면
받아쓰기 시험에서 학생(입력창)이 쓴 글자를 선생님(state)이 매번 받아 적어 칠판에 그대로 보여 주는 방식이다. 칠판(state)에 적힌 것만 화면에 나타난다. 선생님이 안 적으면 학생이 아무리 써도 지워진다.

## 자세히
(React 공식 `<input>` 문서 확인)
- **제어**: 텍스트는 `value`, 체크박스·라디오는 `checked`를 넘기면 리액트가 그 값을 표시하도록 강제한다. 반드시 `onChange`로 state를 갱신해야 한다. 체크박스는 `e.target.checked`.
- **비제어**: `defaultValue` / `defaultChecked`는 **초기값**만 정한다. 현재 값은 DOM이 갖고, 제출 때 `new FormData(e.target)` 등으로 읽는다.
- **자주 나는 문제**
  1. `value`만 주고 `onChange`가 없다 → 입력이 안 되는(읽기 전용) 상태. 해결: `onChange` 추가, 비제어(`defaultValue`), 의도된 읽기 전용이면 `readOnly`.
  2. `null`·`undefined`를 `value`로 → 제어 입력은 항상 문자열(체크박스는 불리언). `useState('')`로 초기화하거나 `apiValue ?? ''`.
  3. "uncontrolled를 controlled로 바꾸는 중" 경고 → 입력은 수명 동안 모드를 바꿀 수 없다. 처음부터 문자열을 준다.
  4. 커서가 튀거나 입력이 이상함 → `onChange`에서 `e.target.value`를 **동기적으로** 그대로 state에 넣는다(`toUpperCase()` 변환이나 `setTimeout` 지연 금지). 키 입력마다 컴포넌트가 재생성되지 않는지(변하는 `key`, 컴포넌트 안에 컴포넌트 정의)도 점검.
- **언제 제어 방식을 쓰나**: 입력값에 따라 즉시 검증·다른 UI 변경·자동 완성·값 제한이 필요할 때. 단순 제출 폼이면 비제어가 간단하다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant I as input
  participant S as state
  U->>I: 글자 입력
  I->>S: onChange → setState(e.target.value)
  S-->>I: 새 value로 다시 렌더
```
```mermaid
flowchart TD
  A["value만 있고 onChange 없음"] --> B["입력이 되돌려짐"]
  C["value=undefined → 문자열"] --> D["제어 전환 경고"]
  E["useState('')"] --> F["정상"]
```

## 예시
```jsx
function Form() {
  const [name, setName] = useState('');
  return (
    <>
      <input value={name} onChange={e => setName(e.target.value)} />
      <p>안녕하세요, {name || '익명'}</p>
    </>
  );
}
```
- 체크박스: `<input type="checkbox" checked={agree} onChange={e => setAgree(e.target.checked)} />`

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 제어 입력 | state가 값을 소유 (`value`+`onChange`) |
| 비제어 입력 | DOM이 값을 소유 (`defaultValue`) |
| [상태 끌어올리기](#lifting-state-up) | 입력 state를 부모로 올려 공유 |
| [컴포넌트·props·state](#react-components-props-state) | 기본 개념 |

## 더 읽을거리
- [`<input>` (React 공식)](https://react.dev/reference/react-dom/components/input) — 제어·비제어와 문제 해결.
