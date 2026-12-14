# 컴포넌트·props·state

> React 화면은 **컴포넌트**(재사용 가능한 UI 조각)로 만들고, 부모가 자식에게 **props**(읽기 전용 입력)를 넘기며, 시간에 따라 바뀌는 값은 **state**(컴포넌트의 기억)로 관리한다.

## 쉽게 말하면
컴포넌트는 레고 블록, props는 블록에 끼우는 라벨("이름: 린, 크기: 100"), state는 블록 안의 메모장이다. 라벨은 받은 대로 쓰고 바꾸지 않으며, 바뀌는 내용은 메모장에 적고 고치면 화면이 다시 그려진다.

## 자세히
React 공식 문서(react.dev)를 확인했다.
- **props**: 부모가 자식에게 JSX 속성으로 전달하는 정보. 객체·배열·함수 등 어떤 값도 가능. 함수 인자처럼 받아 `{ person, size }`로 구조 분해하고 기본값(`size = 100`)을 줄 수 있다. props는 **읽기 전용 스냅샷**이라 컴포넌트가 직접 바꾸면 안 된다("props를 바꾸려 하지 말라"). 사용자 입력에 따라 값을 바꾸려면 state를 쓴다.
- **state**: 렌더 사이에 유지되고, 바뀌면 화면을 갱신하는 컴포넌트의 기억. `const [index, setIndex] = useState(0)`로 현재 값과 **설정 함수**를 받는다. 설정 함수를 호출하면 값이 저장되고 **다시 렌더링**된다.
- **일반 변수가 안 되는 이유**: ① 렌더마다 처음부터 다시 시작해 초기화됨 ② 값을 바꿔도 React가 다시 그릴 이유가 없어 화면이 안 바뀜.
- **렌더링**: React가 컴포넌트 함수를 호출해 무엇을 보여 줄지 계산하는 것. state가 바뀌면 함수가 새 값으로 다시 호출된다(리렌더). 훅(`useState`)은 컴포넌트 최상위에서, 매번 같은 순서로 호출한다.
- 바이브코딩 팁: AI가 만든 코드에서 "값이 안 바뀐다" 문제는 대개 일반 변수를 쓰거나 props를 직접 수정한 경우다.

## 그림으로 보기
```mermaid
flowchart TD
  P["부모 컴포넌트"] -->|"props(읽기 전용)"| C["자식 컴포넌트"]
  C --> S["state: useState"]
  S -->|"setter 호출"| R["리렌더링"]
  R --> C
```
```mermaid
flowchart LR
  V["일반 변수 변경"] --> N["화면 그대로"]
  ST["state 변경"] --> RR["화면 갱신"]
```

## 예시
```jsx
function Avatar({ person, size = 100 }) { /* props */
  return <img src={person.url} width={size} />;
}
function Counter() {
  const [n, setN] = useState(0); /* state */
  return <button onClick={() => setN(n + 1)}>{n}</button>;
}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| props | 위에서 받는 입력, 바꾸지 않음 |
| state | 자기 기억, setter로 변경 |
| 일반 변수 | 렌더마다 초기화, 화면 갱신 없음 |
| [웹 프레임워크](#web-frameworks) | React를 포함한 상위 노드 |

## 더 읽을거리
- [Passing Props to a Component (react.dev)](https://react.dev/learn/passing-props-to-a-component) — props.
- [State: A Component's Memory (react.dev)](https://react.dev/learn/state-a-components-memory) — state와 렌더링.
