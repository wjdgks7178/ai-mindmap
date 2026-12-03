# 콘텐츠 유형별 TTL

> 색인된 문서가 **얼마 동안 믿어도 되는지(TTL, 유효 기간)**를 문서 종류마다 다르게 정하는 방식이다. 가격표처럼 빨리 변하는 것은 짧게, 법령 원문처럼 거의 안 변하는 것은 길게 둔다.

## 쉽게 말하면
냉장고에서 우유는 며칠, 김치는 몇 달, 소금은 몇 년 보관해도 된다. 모든 음식에 "7일"이라는 같은 유통기한을 붙이면 소금은 멀쩡한데 버리고 우유는 상한 채로 먹게 된다. 문서도 **변하는 속도에 맞춰** 기한을 정해야 한다.

## 자세히
(RAG 신선도 메타데이터는 tianpan.co 블로그(2026-04-15)의 예를 인용하고, 일반 원리는 MDN의 HTTP 캐싱 안내를 직접 읽어 비교한다. 블로그 수치는 글의 **예시값**이다.)
- **RAG에서의 예(블로그)**: 가격 정보 약 **7일**, API 레퍼런스 약 **2주**, 규정 정책 약 **6개월**, 보관용 콘텐츠는 **만료 없음**. 글은 TTL이 **제품 결정**이라고 하고 `ttl_days`를 필수 메타데이터로 두라고 한다([RAG 신선도 메타데이터](#freshness-metadata)).
- **웹 캐시와의 유사성(MDN 직접 읽음)**: 저장된 응답은 **나이가 신선도 수명보다 작으면 신선**, 그 후엔 **낡음**이며 낡으면 원본에 **재검증**해야 한다(`Cache-Control: max-age=604800`은 1주). 낡은 것을 바로 버리지 않고 **조건부 요청**(`ETag`/`If-None-Match`)으로 "바뀌지 않았음(304)"을 확인하면 다시 신선해진다. 이 구조는 RAG의 **TTL 초과 시 재검증**([청크 내용 해시](#chunk-content-hash), [원본 확인](#retrieval-time-source-verification))과 닮았다.
- **유형별 정책 예(MDN)**: 버전이 URL에 박힌 **불변 자원**(JS·CSS·이미지)은 `public, max-age=31536000, immutable`(1년), URL이 고정된 **HTML**은 `no-cache`와 검증자로 항상 재검증하고 변경 없으면 304, 개인화 HTML은 `no-cache, private`. 핵심은 **콘텐츠의 변경 방식에 따라 정책을 다르게** 한다는 것이다.
- **휴리스틱 신선도의 교훈(MDN)**: 명시 설정이 없을 때 캐시는 **마지막 수정 이후 경과 시간의 약 10%**를 신선 기간으로 추정(1년 동안 안 바뀌었으면 약 36일). 문서는 이것이 오래된 대체 방식이므로 **명시적으로 설정**하라고 한다. RAG에서도 TTL 없이 두면 시스템이 임의로 믿는 셈이다.
- **정하는 법(일반 원칙)**: ① 문서 유형을 나눈다(가격, API 문서, 정책, 회의록, 보관본) ② 유형별 **변경 빈도**와 **틀렸을 때 비용**으로 TTL을 정한다 ③ 소유자와 재검증 주기를 정한다 ④ TTL이 지난 청크는 제외하거나 재검증 후 `last_verified_at`을 갱신한다([last_verified_at 필터](#last-verified-at-filter)) ⑤ 임계를 지나치게 일괄 설정하면 **절벽 현상**(장수 콘텐츠 일괄 제외)이 생긴다.

## 그림으로 보기
```mermaid
flowchart LR
  P["가격표 7일"] --> T["TTL 초과?"]
  A["API 문서 2주"] --> T
  R["규정 6개월"] --> T
  H["보관본 만료 없음"] --> T
  T -->|"예"| V["재검증 후 갱신 또는 제외"]
  T -->|"아니오"| OK["서비스"]
```
```mermaid
flowchart TD
  F["신선(age < TTL)"] --> S["낡음(age ≥ TTL)"]
  S --> RV["원본에 재검증"]
  RV -->|"변경 없음"| F
  RV -->|"변경됨"| U["재임베딩·upsert"]
```

## 예시
```yaml
ttl_days:
  price_sheet: 7
  api_reference: 14
  policy: 180
  archive: null        # 만료 없음
```
- 업무 장면: 고객 지원 챗봇에서 요금표 청크가 7일 지나면 원본에서 재검증하고, 약관 청크는 6개월마다 점검한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 콘텐츠 유형별 TTL | 유형마다 다른 유효 기간 |
| [last_verified_at 필터](#last-verified-at-filter) | 마지막 검증 시각 기준 제외 |
| HTTP `max-age` | 웹 캐시의 동일 개념 |
| [RAG 신선도 SLA](#rag-freshness-sla) | 허용 지연의 서비스 수준 목표 |

## 더 읽을거리
- [HTTP caching (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching) — 신선·낡음·재검증, 콘텐츠 유형별 정책(직접 읽음).
- [Stale retrieval and RAG data quality (tianpan.co)](https://tianpan.co/blog/2026/04/15/stale-retrieval-rag-data-quality) — 유형별 TTL 예(앞 노드에서 직접 확인, 개인 블로그).
