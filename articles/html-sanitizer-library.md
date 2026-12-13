# HTML 정화 라이브러리

> 사용자가 입력한 **HTML(리치 텍스트)을 안전한 부분만 남기고 걸러 주는 검증된 도구.** 정규식으로 `<script>`를 지우는 식의 직접 구현보다 훨씬 안전하다. 대표적인 것이 **DOMPurify**다.

## 쉽게 말하면
위험물 검색대에서 가방을 열어 허용된 물건만 남기고 나머지는 빼는 전문 직원이다. 직접 만든 눈대중 검사(문자열 치환)는 교묘하게 숨긴 물건을 놓치지만, 오랜 시간 공격을 겪은 전문 도구는 훨씬 많은 수법을 안다.

## 자세히
(DOMPurify GitHub README를 2026-12-13에 읽었다. 이 시점 최신은 v3.5.1이라고 적혀 있다.)
- **DOMPurify란(README)**: HTML·MathML·SVG를 위한 DOM 기반 XSS 정화기. "DOM-only, super-fast, uber-tolerant"라고 스스로 소개하며, 보안 회사 cure53이 운영한다.
- **기본 사용**: `DOMPurify.sanitize(dirty)`가 정화된 HTML 문자열을 돌려준다. 기본값은 HTML, SVG, MathML을 허용하며 `USE_PROFILES`로 HTML만 허용하도록 줄일 수 있다.
- **설정(README)**
  - `ALLOWED_TAGS`: 엄격한 **허용 목록**(allow-list) 지정.
  - `FORBID_ATTR`: 특정 속성 금지.
  - `USE_PROFILES`: HTML·SVG·MathML 중 요소 묶음을 고른다. `ALLOWED_TAGS`/`ALLOWED_ATTR`를 덮어쓰므로 **같이 쓰지 말라**고 한다.
  - `setConfig`(지속 설정)와 hook으로 동작을 바꿀 수 있다.
- **서버(Node.js)에서**: DOM 구현이 필요해 보통 jsdom을 쓴다. README는 **최신 jsdom**을 강하게 권하는데, 옛 버전에는 DOMPurify가 정상이어도 XSS가 가능한 알려진 경로가 있기 때문이다. happy-dom은 안전하다고 보지 않는다고 적는다.
- **보안 수칙(README)**
  - **항상 최신으로 유지**한다(보안 릴리스는 메일링 리스트로 공지).
  - **정화한 결과를 다시 수정하지 말 것.** 수정하면 보호가 풀릴 수 있다(변이 XSS 등 우회 유형이 위키에 문서화됨).
  - 닫힌 shadow root 안의 내용은 정화할 수 없으므로 신뢰할 수 없는 마크업은 문자열로 넘긴다.
- **언제 쓰나(일반 원칙)**: 댓글·게시글·메일 본문처럼 **HTML 서식을 허용해야 할 때**. 서식이 필요 없다면 정화보다 [출력 인코딩](#output-encoding)으로 텍스트로만 보여 주는 편이 더 단순하고 안전하다.

## 그림으로 보기
```mermaid
flowchart LR
  U["사용자 입력 HTML"] --> S["DOMPurify.sanitize<br/>허용 목록 적용"]
  S --> O["안전한 HTML"]
  O --> R["화면에 렌더링"]
```
```mermaid
flowchart TD
  Q{"서식(HTML)이 꼭 필요?"} -->|"아니오"| E["텍스트로 출력 인코딩"]
  Q -->|"예"| D["검증된 정화 라이브러리"]
  D --> X["정화 후 재수정 금지<br/>라이브러리 최신 유지"]
```

## 예시
```js
import DOMPurify from "dompurify";
const clean = DOMPurify.sanitize(userHtml, {
  ALLOWED_TAGS: ["b", "i", "p", "a"],
  ALLOWED_ATTR: ["href"],
});
element.innerHTML = clean;
```
- 바이브코딩으로 만든 게시판이 `innerHTML = userInput`을 쓰고 있다면 AI에게 "DOMPurify로 정화하거나 textContent를 쓰도록 고쳐 줘"라고 요청한다.
- 교육 소재: `<img src=x onerror=...>` 같은 입력을 정화 전후로 비교해 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [XSS](#xss) | 공격 종류. 정화 라이브러리는 그 방어 도구 |
| [출력 인코딩](#output-encoding) | HTML 문자를 무해한 텍스트로 바꿔 출력. 서식은 사라짐 |
| [차단 목록의 약점](#denylist-weakness) | "나쁜 것 지우기" 방식의 한계. 정화기는 허용 목록 중심 |
| [허용 목록 검증](#allowlist-validation) | 허용한 것만 통과시키는 원칙 |

## 더 읽을거리
- [DOMPurify (GitHub)](https://github.com/cure53/DOMPurify) — 사용법·설정·서버 사용·보안 수칙(직접 읽음).
