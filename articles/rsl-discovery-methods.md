# RSL 발견 방법

> RSL 라이선스 문서는 만들어 두기만 하면 소용없고, 크롤러가 **찾을 수 있어야** 한다. 사양은 robots.txt의 `License:` 줄, HTTP `Link` 헤더, HTML `<link>`, RSS 요소, 미디어 파일 메타데이터의 다섯 가지 위치를 정의한다.

## 쉽게 말하면
가게 이용 규칙을 정문 안내판, 영수증 뒷면, 매장 안내 방송, 메뉴판 귀퉁이에 모두 붙여 두는 것과 같다. 손님은 어디서든 규칙을 볼 수 있고, 여러 곳의 규칙이 다르면 **가장 엄격한 쪽**을 따라야 한다.

## 자세히
(공식 사양 rslstandard.org/rsl, RSL-SPEC-1.0 2025-12-10을 직접 읽음. 앞 10만 자만 읽었다.)
1. **robots.txt `License:`**: `License: https://example.com/license.xml`. `User-agent` 그룹 밖에 있으면 전역, 그룹 안에 있으면 그 그룹을 고른 클라이언트에만 적용. 여러 줄 가능. 이 줄은 `Allow`/`Disallow`를 바꾸지 않는다.
2. **HTTP `Link` 헤더**: `Link: <https://example.com/license.xml>; rel="license"; type="application/rsl+xml"`. HTML이 아닌 응답에도 쓸 수 있다.
3. **HTML**: `<link rel="license" type="application/rsl+xml" href="...">`로 연결하거나 `<script type="application/rsl+xml">` 안에 **인라인** XML을 넣는다(인라인은 `<content>` 정확히 하나). 연결 범위는 부모 요소와 자손. `<head>` 밖의 `<link rel="license">`는 클라이언트 확장이며 표준 HTML이 아니라고 사양이 밝힌다.
4. **RSS**: `<rss xmlns:rsl="https://rslstandard.org/rsl">` 선언 후 `<rsl:content url=...>`을 항목 안에 둔다. `url`은 피드와 같은 출처여야 하고 모든 요소에 `rsl:` 접두사. 사양은 RSS만 다루고 Atom은 언급하지 않는다.
5. **미디어·데이터 파일**: EPUB `<metadata>`, XMP, ID3, PNG `iTXt` 등에 `<rsl:rsl>`로 감싼 조각을 넣는다. `<rsl:content>` 하나와 비어 있지 않은 고정 `url` 필요.
- **우선순위·충돌 규칙(사양)**: 그룹 범위 robots.txt 라이선스는 전역을 이긴다. 페이지 수준이 사이트 수준을 이긴다(더 구체적인 쪽). 발견된 라이선스끼리 충돌하면 **가장 제한적인 조합**을 적용한다. 한 문서 안에서는 금지가 허용을 이긴다. 클라이언트는 **모든 연결 지점을 확인**해야 하고, 유효한 라이선스가 하나도 없으면 라이선스가 없는 자산으로 본다. 캐시는 `max-age`(기본 30일)에 따라 재검증한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["robots.txt License:"] --> C["크롤러가 모든 지점 확인"]
  B["HTTP Link 헤더"] --> C
  D["HTML link · script"] --> C
  E["RSS rsl:content"] --> C
  F["파일 메타데이터"] --> C
  C --> R{"충돌하나?"}
  R -->|"예"| S["가장 제한적인 조합 적용"]
  R -->|"아니오"| U["그 조건 적용"]
```
```mermaid
flowchart TD
  X["없음"] --> Y["유효한 라이선스 없음"]
  Y --> Z["unlicensed 자산으로 취급"]
```

## 예시
```
# robots.txt
License: https://example.com/license.xml
User-agent: *
Allow: /
```
```html
<link rel="license" type="application/rsl+xml" href="https://example.com/rsl-license.xml">
```
- 업무 장면: 블로그 전체 규칙은 robots.txt에, 유료 리포트 한 건의 규칙은 그 페이지 `<link>`로 두면 더 구체적인 페이지 규칙이 이긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RSL 발견 | 라이선스를 찾는 위치 |
| [RSL XML 요소](#rsl-xml-elements) | 라이선스 안에 적는 내용 |
| [robots.txt 기본](#robots-txt-basics) | 접근 허용/차단. `License:`는 거기에 URL을 덧붙이는 줄 |
| [RSL 집행의 한계](#rsl-enforcement-gap) | 찾은 뒤에 지키게 하는 문제 |

## 더 읽을거리
- [RSL 1.0 Specification](https://rslstandard.org/rsl) — 발견 방법·우선순위 규칙(직접 읽음).
