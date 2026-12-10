# DOM clobbering

> HTML의 `id`·`name` 속성이 **전역·문서 객체의 같은 이름 속성을 덮어써** 스크립트 동작을 바꾸는 공격. DOMPurify는 `SANITIZE_DOM`으로 방어한다.

## 쉽게 말하면
이름표를 붙여 같은 이름의 진짜 서랍을 가려 버려, 직원이 엉뚱한 서랍을 여는 것이다.

## 자세히
(DOMPurify README 직접 확인.)
- `SANITIZE_DOM`(기본 켜짐): 출력에서 clobbering 보호. 끄면 약간의 XSS 위험.
- `SANITIZE_NAMED_PROPS`(기본 꺼짐): `id`·`name` 값 앞에 `user-content-`를 붙여 더 엄격히 격리.
- 공격 개념의 예(일반 설명): `<img name="cookie">` 같은 요소가 `document.cookie` 접근 코드에 영향을 줄 수 있다.
- 사용자 HTML을 허용하는 기능(게시판·에디터)에서 `id`·`name` 허용 여부를 정책으로 정한다.

## 그림으로 보기
```mermaid
flowchart TD
  H["사용자 HTML: id=config"] --> W["window.config가 요소로 덮임"]
  W --> X["스크립트가 잘못된 값 사용"]
```

## 예시
게시글 본문에 허용 태그만 남기고 `name`·`id`는 제거하거나 접두어를 붙인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| DOM clobbering | id·name으로 속성 덮기 |
| XSS | 스크립트 실행 |

## 더 읽을거리
- [GitHub: cure53/DOMPurify](https://github.com/cure53/DOMPurify) — README 직접 읽음.
