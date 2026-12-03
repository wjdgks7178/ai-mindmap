# HTML 정제 (DOMPurify)

> 신뢰할 수 없는 HTML을 화면에 넣어야 할 때 **위험한 태그·속성·스크립트를 제거해 안전한 HTML로 바꿔 주는** 라이브러리가 DOMPurify다. HTML·SVG·MathML을 처리하는 XSS 정제기로, 보안 전문 회사 cure53이 관리한다.

## 쉽게 말하면
외부에서 온 소포를 열기 전 **엑스레이 검색대**에 통과시켜 칼·폭발물(스크립트)만 빼고 안전한 물건은 그대로 전달하는 것이다. 직접 "이 단어는 위험"이라고 찾는 것(정규식)보다 검색대가 훨씬 정확하다.

## 자세히
(출처: DOMPurify GitHub 저장소 README를 열어 확인, 2026-12-03. 버전은 문서 기준 v3.5.1이며 바뀔 수 있다.)
- **기본 사용**: `DOMPurify.sanitize(dirty)`가 정제된 HTML을 반환한다. 기본으로 HTML·SVG·MathML을 허용하고, HTML만 쓰려면 `{ USE_PROFILES: { html: true } }`.
- **설정**: `ALLOWED_TAGS: ['b']`로 굵은 글씨만 허용, `FORBID_ATTR: ['style']`로 안전한 마크업에서도 `style` 속성 제거. **`USE_PROFILES`는 `ALLOWED_TAGS`·`ALLOWED_ATTR`를 덮어쓰므로 함께 쓰지 않는다.**
- **보안 주의**: **정제한 뒤 마크업을 다시 수정하면 보호가 깨질 수 있다.** README는 mutation XSS, 네임스페이스 혼동, DOM clobbering 같은 공격 유형을 방어한다고 설명하며 위키의 우회 이력에 정리돼 있다. 즉 정제가 마지막 단계여야 한다.
- **최신 유지**: 서버 측에서는 **jsdom을 최신으로** 유지(오래된 버전에 XSS 관련 알려진 버그). Node.js에서는 jsdom과 함께 쓰고, README는 happy-dom이 DOMPurify와 쓰기에 안전하다고 보지 않는다고 한다. 지원하지 않는 브라우저에서는 **입력을 그대로 반환**하므로 `isSupported`를 확인한다. 취약점은 공개 이슈가 아닌 메일로 보고.
- **언제 쓰나**: 마크다운·리치 텍스트·사용자 HTML을 `innerHTML`·`dangerouslySetInnerHTML`로 렌더링해야 할 때. **가능하면 텍스트로만 출력(`textContent`)하고**, HTML이 꼭 필요할 때만 정제한다.
- **다른 방어와 조합**: 출력 인코딩, [CSP](#csp), `HttpOnly` 쿠키([쿠키 속성](#cookie-attributes))를 함께 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  D["사용자 입력 HTML<br/>&lt;img onerror=...&gt;"] --> S["DOMPurify.sanitize"]
  S --> C["안전한 HTML"]
  C --> R["화면 렌더링"]
```
```mermaid
flowchart TD
  A["정제 후 다시 수정"] --> X["보호 무효화 위험"]
  B["정제가 마지막 단계"] --> OK["안전"]
```

## 예시
```js
import DOMPurify from "dompurify";
const clean = DOMPurify.sanitize(userHtml, { USE_PROFILES: { html: true } });
element.innerHTML = clean;
```
아이디어: 일반 텍스트면 `element.textContent = userText;` — 정제도 필요 없다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| DOMPurify(정제) | 위험 요소를 제거한 HTML을 돌려줌 |
| 출력 인코딩 | 특수문자를 이스케이프해 텍스트로 표시 |
| [CSP](#csp) | 실행 단계에서 브라우저가 스크립트 제한 |
| [XSS](#xss) | 막으려는 공격 |
| 정규식 필터 | 우회가 쉬워 정제 도구로 부적절 |

## 더 읽을거리
- [DOMPurify (GitHub)](https://github.com/cure53/DOMPurify) — 사용법, 설정, 보안 주의와 환경별 안내(열어서 확인).
