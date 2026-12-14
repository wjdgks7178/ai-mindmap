# textContent vs innerHTML

> 웹 페이지의 요소에 글자를 넣을 때 `textContent`는 **문자열을 그대로 글자로** 넣고, `innerHTML`은 문자열을 **HTML로 해석**해 요소로 만든다. 사용자 입력이나 AI가 만든 문자열을 `innerHTML`로 넣으면 XSS 공격에 노출될 수 있다.

## 쉽게 말하면
편지를 우편함에 넣을 때 `textContent`는 내용을 **그냥 읽기만** 하는 방식이고, `innerHTML`은 편지 안의 "이 명령대로 실행하라"는 쪽지까지 **그대로 실행**해 주는 방식이다. 모르는 사람이 보낸 편지는 읽기만 해야 안전하다.

## 자세히
(MDN "Node: textContent" 문서를 2026-12-14에 읽었다.)
- **차이(MDN)**: `Element.innerHTML`은 HTML을 가져오거나 설정하고, `Node.textContent`는 일반 텍스트를 다룬다. `textContent`는 HTML을 파싱하지 않으므로 `<`, `>` 같은 문자가 그대로 글자로 표시된다.
- **MDN의 권고**: "요소 안의 텍스트를 가져오거나 설정하는 데 `innerHTML`을 쓰지 말라. 원시 HTML을 다루고 **XSS 공격에 취약할 수 있기 때문**이다." 또한 텍스트에 HTML이 없다고 확신해도 `innerHTML`은 덜 의미 있고 **HTML 파서를 호출하므로 더 느리다.**
- **XSS의 의미**: 공격자가 만든 문자열이 스크립트로 실행되는 취약점이다. 예를 들어 `<img src=x onerror=alert(1)>`를 `innerHTML`로 넣으면 이미지 요소가 만들어져 `onerror` 코드가 실행될 수 있다. `textContent`로 넣으면 그 문자열이 화면에 글자로만 보인다.
- **언제 innerHTML이 필요한가(해석)**: 서식이 있는 HTML을 의도적으로 보여 줄 때. 이때는 **신뢰할 수 없는 문자열을 반드시 정화(sanitize)**한다(예: [DOMPurify](#dompurify)). 정화 없이 사용자 입력을 넣지 않는다.
- **AI 생성 코드의 흔한 문제(해석)**: 바이브코딩으로 만든 웹앱이 채팅 메시지나 댓글을 `innerHTML`로 그려 XSS 구멍이 생기는 일이 흔하다. 코드 검토 때 `innerHTML`, `dangerouslySetInnerHTML`(React) 검색이 첫 점검 항목이다.
- **프레임워크**: React는 JSX의 `{value}`를 기본으로 텍스트 이스케이프해 안전하지만 `dangerouslySetInnerHTML`은 위험을 감수한다는 이름 그대로다(React 문서는 이 지도에서 직접 읽지 않았다).

## 그림으로 보기
```mermaid
flowchart TD
  S["문자열 &lt;img onerror=…&gt;"] --> T["textContent"]
  S --> H["innerHTML"]
  T --> T1["글자로 표시<br/>안전"]
  H --> H1["요소 생성·스크립트 실행 가능<br/>XSS 위험"]
```
```mermaid
flowchart LR
  I["신뢰할 수 없는 입력"] --> Q{"HTML 서식이 필요?"}
  Q -- "아니오" --> TC["textContent"]
  Q -- "예" --> SAN["정화(DOMPurify) 후 innerHTML"]
```

## 예시
```js
const el = document.getElementById("msg");
el.textContent = userInput;        // 안전: 글자로만 표시
// el.innerHTML = userInput;       // 위험: HTML로 해석됨
```
- 업무: 채팅 UI 코드 리뷰에서 `innerHTML` 사용 부분을 찾아 `textContent`로 바꾸거나 정화 단계를 추가한다.
- 교육 소재: 같은 문자열을 두 방식으로 넣어 화면 차이를 직접 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `textContent` | 텍스트로만 삽입. 파싱 없음, 빠름 |
| `innerHTML` | HTML로 해석. 서식 가능, XSS 위험 |
| [XSS](#xss) | 악성 스크립트 삽입 공격 |
| [DOMPurify](#dompurify) | 위험한 HTML을 제거하는 정화 라이브러리 |

## 더 읽을거리
- [Node: textContent (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent) — innerHTML과의 차이와 XSS 경고(직접 읽음).
