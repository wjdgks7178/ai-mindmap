# 출력 인코딩

> 사용자가 넣은 데이터를 화면(HTML·속성·URL 등)에 내보낼 때, 그 위치(컨텍스트)에 맞는 규칙으로 특수 문자를 안전하게 바꿔서 코드가 아니라 글자로만 보이게 하는 XSS 방어의 핵심 기법.

## 쉽게 말하면
편지 봉투에 "받는 사람: 김철수; 그리고 집 불 지르기"라고 쓰여 있어도, 우체부가 이를 **지시가 아니라 주소로 적힌 글자**로만 읽으면 문제가 없다. 출력 인코딩은 `<script>` 같은 위험한 글자를 "그냥 글자 `<script>`"로 바꿔 브라우저가 코드로 해석하지 못하게 만드는 일이다. 입력 검사보다 **내보내는 순간**에 하는 것이 중요하다.

## 자세히
(확인: OWASP "Cross Site Scripting Prevention Cheat Sheet" 직접 열람, 2026-12. 1차 출처.)
- **원칙**: 신뢰할 수 없는 데이터는 **모두 텍스트로 취급**하고 페이지에 닿는 **모든 곳**에서 보호한다. 문서의 표현: "99곳을 보호하고 1곳을 놓쳐도 여전히 취약하다".
- **프레임워크 기본값부터**: 프레임워크의 자동 이스케이프를 쓰고, `dangerouslySetInnerHTML`(React), Angular의 `bypassSecurityTrust*`, Lit의 `unsafeHTML` 같은 **탈출구**는 XSS를 다시 연다.
- **컨텍스트별 규칙**:
  - **HTML 본문**: HTML 엔티티 인코딩(`&`, `<`, `>`, `"`, `'`).
  - **HTML 속성**: 속성 값을 **항상 따옴표로 감싸고** 속성 인코더를 쓴다. 속성 이름은 고정한다.
  - **JavaScript**: 정확한 컨텍스트용으로 유지되는 인코더를 쓰고, 신뢰할 수 없는 코드나 식별자를 넣지 않는다.
  - **CSS**: 신뢰할 수 없는 데이터를 CSS에 끼워 넣지 않는다. 고정된 속성에 허용 목록의 값으로 `element.style.setProperty()`를 쓴다.
  - **URL**: 매개변수 값은 퍼센트 인코딩(`encodeURIComponent()`), `href`·`src`는 `http`/`https`만 허용한다.
- **안전한 싱크**: `textContent`, `value`, 고정 속성명의 `setAttribute()`, `createTextNode()`. `innerHTML`은 피하고 신뢰할 수 없는 입력을 `document.createElement()`에 바로 넣지 않는다.
- **HTML이 꼭 필요하면**: DOMPurify 같은 유지되는 라이브러리로 **정화(sanitize)**하고 정화 뒤 출력을 고치지 않으며 라이브러리를 최신으로 유지한다.
- **피할 컨텍스트**: `<script>` 블록 안, HTML 주석, 이벤트 핸들러 문자열, `eval()`·`setTimeout()`·`setInterval()` 호출.
- **다층 방어**: CSP는 보조 수단, Trusted Types(지원 시), 쿠키 속성, WAF — WAF는 컨텍스트 인식 인코딩이나 안전한 DOM API를 대체하지 못한다.
- **안티패턴**: CSP만 믿기, 전역 인터셉터·필터에 의존하기(렌더링 컨텍스트를 몰라 DOM 기반 XSS를 놓친다).

## 그림으로 보기
```mermaid
flowchart LR
  U["사용자 입력<br/>&lt;script&gt;alert(1)&lt;/script&gt;"] --> E["출력 인코딩<br/>컨텍스트별"]
  E --> B["화면에 글자로 표시"]
  U -.->|"인코딩 없이 innerHTML"| X["스크립트 실행 (XSS)"]
```
```mermaid
flowchart TD
  C["출력 위치"] --> C1["HTML 본문: 엔티티 인코딩"]
  C --> C2["속성: 따옴표 + 속성 인코더"]
  C --> C3["URL: 퍼센트 인코딩 + http/https 허용"]
  C --> C4["CSS·JS: 직접 삽입 금지"]
```

## 예시
댓글 `<img src=x onerror=alert(1)>`을 React에서 `{comment}`로 출력하면 자동 이스케이프로 글자 그대로 보인다. 같은 값을 `dangerouslySetInnerHTML`에 넣으면 이벤트 핸들러가 실행되므로 HTML이 필요하면 DOMPurify로 정화한 뒤에만 쓴다(OWASP 지침을 적용한 설명).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 출력 인코딩 | 내보낼 때 위치에 맞게 변환(핵심 방어) |
| 입력 검증 | 들어올 때 형식 확인(보완) |
| [정화(DOMPurify)](#dompurify) | 허용된 HTML만 남기기 |
| [CSP](#csp) | 스크립트 실행 출처를 제한하는 보조 방어 |

## 더 읽을거리
- [Cross Site Scripting Prevention Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) — 컨텍스트별 규칙·안전한 싱크(직접 읽음, 1차 출처).
