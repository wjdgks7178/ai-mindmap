# 부정 응답 캐시

> 부정 응답 캐시(negative caching)는 DNS 리졸버가 **"그 이름이나 레코드는 없다"는 답까지 일정 시간 기억**하는 동작이다. 그래서 방금 새로 만든 DNS 레코드가 한동안 보이지 않을 수 있다.

## 쉽게 말하면
"이 책은 도서관에 없어요"라는 답을 사서가 메모해 두고 한동안 같은 질문에 그 답만 반복하는 것과 같다. 그 사이에 책이 들어와도 메모가 지워질 때까지는 "없다"고 답한다.

## 자세히
RFC 2308(부정 캐시, datatracker.ietf.org)을 직접 열어 확인했다.
- **목적**: 이름이나 레코드가 없다는 사실도 캐시해 응답 시간과 질의 트래픽을 줄인다. 캐시를 하는 리졸버라면 부정 캐시를 **반드시** 해야 한다(RFC에서 의무).
- **NXDOMAIN**: 이름 자체가 존재하지 않음. 캐시 키는 질의 이름과 클래스이며 레코드 유형과 무관하다.
- **NODATA**: 이름은 있지만 요청한 유형의 레코드가 없음. 키는 이름·유형·클래스. 별도 응답 코드가 없어 리졸버가 응답에서 추론한다.
- **부정 TTL**: 권한 서버가 응답의 authority 섹션에 존 SOA 레코드를 넣고, 부정 TTL은 **SOA 레코드 자체의 TTL과 SOA의 MINIMUM 필드 중 작은 값**이다. MINIMUM의 옛 의미는 폐기됐고 기본 레코드 TTL은 `$TTL` 지시어가 맡는다. 부정 응답은 다른 캐시 응답처럼 TTL이 줄어들어 0이 되면 재사용하면 안 된다.
- **한도**: SOA가 없는 부정 응답은 캐시하지 말아야 한다. 리졸버는 부정 TTL에 상한을 둘 수 있고 RFC는 **1~3시간**을 합리적인 기본값으로 제안하며 **하루를 넘는 값은 문제**를 일으켰다고 한다.
- **새 레코드에 미치는 영향**(RFC가 직접 다루지는 않지만 규칙에서 따라 나옴): 최근 "없음"으로 확인한 이름에 레코드를 추가하면, 캐시된 부정 응답이 만료될 때까지 새 레코드가 보이지 않을 수 있다. SOA TTL과 MINIMUM이 그 지연의 상한을 정하므로, 곧 레코드를 추가할 예정이면 값을 짧게 두는 것이 유리하다.
- **운영 시사점**(제안): 새 서브도메인을 만들기 직전에 그 이름을 조회해 두면(예: 접속 테스트) 부정 응답이 캐시될 수 있으므로, 레코드를 먼저 만들고 확인하는 순서가 안전하다. 인증서 발급 직전 TXT 확인도 같은 이유로 전파 지연을 염두에 둔다([TXT 인증](#txt-record-verification)).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant R as 리졸버
  participant A as 권한 DNS
  U->>R: new.example.com?
  R->>A: 질의
  A-->>R: NXDOMAIN + SOA
  R->>R: 부정 TTL만큼 캐시
  Note over A: 그 사이 레코드 생성
  U->>R: new.example.com?
  R-->>U: 캐시된 NXDOMAIN(아직 없음)
```
```mermaid
flowchart TD
  T["부정 TTL"] --> M["min(SOA TTL, SOA MINIMUM)"]
  M --> C["리졸버가 상한을 둘 수 있음(1~3시간 제안)"]
```

## 예시
- 새 서브도메인 `app.example.com`에 접속해 보고 "없음"이 뜬 직후 DNS 레코드를 만들면 몇 분~수 시간 동안 일부 사용자에게 계속 "없음"이 보일 수 있다.
- 확인: `dig app.example.com` 결과의 authority 섹션 SOA와 `dig SOA example.com`의 TTL·MINIMUM을 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 부정 캐시 | "없음" 응답을 캐시 |
| 긍정 캐시 | 레코드 값을 캐시(레코드 TTL) |
| NXDOMAIN | 이름이 존재하지 않음 |
| NODATA | 이름은 있으나 해당 유형 없음 |

## 더 읽을거리
- [RFC 2308: Negative Caching of DNS Queries](https://datatracker.ietf.org/doc/html/rfc2308) — 부정 캐시 규칙.
- [Challenge Types (Let's Encrypt)](https://letsencrypt.org/docs/challenge-types/) — DNS 반영 지연이 영향을 주는 DNS-01.
