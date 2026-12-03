# RSL XML 요소

> RSL 1.0 문서는 `<rsl>` 아래 `<content>`(대상) → `<license>`(조건) → `<permits>`·`<prohibits>`·`<payment>` 등으로 이어지는 **XML 트리**로 "이 콘텐츠를 누가·무엇에·얼마에 쓸 수 있는지"를 적는다.

## 쉽게 말하면
문 앞의 안내문이다. 맨 위에 "이 안내문은 RSL 규격입니다"(rsl), 그 아래 "이 방(콘텐츠) 이야기입니다"(content), 그 안에 "들어와도 되는 일"(permits), "하면 안 되는 일"(prohibits), "이용료"(payment)를 칸칸이 적는다.

## 자세히
(공식 사양 rslstandard.org/rsl 요약 페이지를 직접 읽음. **RSL-SPEC-1.0, 2025-12-10 Recommendation**, 이전 0.9, 네임스페이스 `https://rslstandard.org/rsl`. 페이지 앞 10만 자만 읽었다.)
- **`<rsl>`**: 루트. `xmlns` 필수, `max-age`(일, 선택)가 없으면 클라이언트는 30일을 기본으로 캐시한다.
- **`<content>`**: `url` 필수, `server`(OLP 라이선스 서버)·`encrypted`(기본 false)·`lastmod` 선택. 하나 이상의 `<license>`를 담는다.
- **`<license>`**: `<permits>`·`<prohibits>`·`<payment>`·`<reporting>`·`<legal>`을 담는 상자.
- **`<permits>` / `<prohibits>`**: `type`이 `usage`·`user`·`geo`. 값은 공백으로 구분. **금지가 허용보다 우선**. usage 값: `all`, `ai-all`, `ai-train`, `ai-input`, `ai-index`, `search`. user 값: `commercial`, `non-commercial`, `education`, `government`, `personal`. geo 값: ISO 3166-1 alpha-2 국가 코드.
- **`<payment>`**: `type`이 `purchase`·`subscription`·`training`·`crawl`·`use`·`contribution`·`attribution`·`free`. 자식으로 `<standard>`(공유 라이선스 틀의 URL), `<custom>`(게시자 고유 절차 URL), `<amount currency="USD">`(ISO 4217), `<accepts type=...>`(예: `application/x402+json` 결제 방식).
- **`<reporting>`**: `telemetry`·`provenance`·`audit` 중 의무 보고, `profile` URI 필수. **`<legal>`**: 보증·면책·증명·연락처.
- **기타**: `<alternate>`(보관본·JSON 등 대체 표현), `<schema>`(Schema.org 메타데이터), `<copyright>`(`person`/`organization`, 연락처), `<terms>`(사람이 읽는 추가 약관 URL).

## 그림으로 보기
```mermaid
flowchart TD
  R["rsl"] --> C["content url"]
  C --> L["license"]
  L --> P["permits<br/>usage · user · geo"]
  L --> X["prohibits<br/>금지가 우선"]
  L --> Pay["payment<br/>type + amount"]
  L --> Rep["reporting"]
  L --> Leg["legal"]
```
```mermaid
flowchart LR
  A["permits: search"] --> D{"충돌?"}
  B["prohibits: ai-train"] --> D
  D -->|"같은 범위"| W["금지가 이김"]
```

## 예시
```xml
<rsl xmlns="https://rslstandard.org/rsl">
  <content url="/" server="https://api.example.com">
    <license>
      <permits type="usage">search</permits>
      <prohibits type="usage">ai-train</prohibits>
      <payment type="crawl">
        <amount currency="USD">0.01</amount>
        <standard>https://example.com/crawl-policy</standard>
      </payment>
    </license>
  </content>
</rsl>
```
- 읽는 법: 검색은 허용, AI 학습은 금지, 크롤링은 한 번에 0.01달러(라이선스 서버 경유).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RSL XML | 조건을 적는 문서 형식 |
| [RSL 발견 방법](#rsl-discovery-methods) | 이 문서를 크롤러가 찾는 경로 |
| [robots.txt](#robots-txt-basics) | 접근 허용/차단만 말함. RSL은 가격·용도까지 |
| [집단 라이선스 RSL](#collective-licensing-rsl) | 표준과 집단 협상 구조 전체 |

## 더 읽을거리
- [RSL 1.0 Specification](https://rslstandard.org/rsl) — 요소·속성·어휘 전체(직접 읽음, 앞 10만 자).
