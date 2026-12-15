# 상태 끌어올리기

> **상태 끌어올리기(lifting state up)**는 두 컴포넌트가 함께 바뀌어야 할 때, 각자 가진 state를 지우고 **가장 가까운 공통 부모**로 옮겨 props로 내려주는 리액트 설계 방식이다.

## 쉽게 말하면
룸메이트 둘이 각자 냉장고 메모를 따로 쓰면 서로 모른다. 현관에 공용 화이트보드 하나를 두고 둘 다 거기를 보게 하면 항상 같은 내용을 본다. 공용 화이트보드가 "공통 부모의 state"다.

## 자세히
(React 공식 "Sharing State Between Components" 확인)
- **세 단계**
  1. 자식에서 `useState`를 제거하고 값을 **props**로 받게 한다(예: `isActive`).
  2. 공통 부모에서 고정값을 내려 보내 연결을 확인한다.
  3. 부모에 state를 두고, 값과 **이벤트 핸들러**(예: `onShow`)를 자식에게 내려 보낸다.
- **단일 진실 공급원(single source of truth)**: state 하나는 한 컴포넌트가 소유한다. 복제하지 않고 위로 옮겨 공유. 앱이 커지면 위아래로 이동할 수 있다.
- **제어 vs 비제어 컴포넌트**: 비제어는 자기 state로 동작해 쓰기 쉽고, 제어는 중요한 값이 props로 와서 부모가 행동을 결정한다. 실무에서는 섞어 쓴다.
- **아코디언 예**: 패널마다 `isActive` boolean을 두면 여러 개가 동시에 열린다. 부모가 `activeIndex` 하나만 가지고 `isActive={activeIndex === 0}`로 내려 주면 **항상 하나만** 열린다. boolean 두 개보다 인덱스 하나가 불가능한 상태를 막는다.
- 한계: 많은 단계로 props를 전달하면 번거롭다(prop drilling) → 컨텍스트·상태 라이브러리 고려(일반 지식, 이 글에서 확인 안 함).

## 그림으로 보기
```mermaid
flowchart TD
  subgraph 전["전: 각자 state"]
    P1["Panel A (isActive)"]
    P2["Panel B (isActive)"]
  end
  subgraph 후["후: 부모가 state"]
    AC["Accordion (activeIndex)"]
    AC -->|"isActive, onShow"| Q1["Panel A"]
    AC -->|"isActive, onShow"| Q2["Panel B"]
  end
```
```mermaid
sequenceDiagram
  participant U as 사용자
  participant C as 자식 Panel
  participant P as 부모 Accordion
  U->>C: Show 클릭
  C->>P: onShow() 호출
  P->>P: setActiveIndex(1)
  P-->>C: 새 isActive 내려줌
```

## 예시
```jsx
function Accordion() {
  const [activeIndex, setActiveIndex] = useState(0);
  return (<>
    <Panel isActive={activeIndex === 0} onShow={() => setActiveIndex(0)}>…</Panel>
    <Panel isActive={activeIndex === 1} onShow={() => setActiveIndex(1)}>…</Panel>
  </>);
}
```
- 화면 두 곳(검색창과 결과 목록)이 같은 검색어를 써야 하면 검색어 state를 둘의 부모로 올린다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 상태 끌어올리기 | 공통 부모가 소유·내려줌 |
| 상태 복제 | 같은 값을 둘이 가져 어긋남 |
| 컨텍스트 | 깊은 트리에 props 없이 전달 |
| [컴포넌트·props·state](#react-components-props-state) | 상위 개념 |
| [제어 컴포넌트 입력](#controlled-input) | 입력창을 부모 state로 제어 |

## 더 읽을거리
- [Sharing State Between Components (React 공식)](https://react.dev/learn/sharing-state-between-components) — 단계와 아코디언 예.
