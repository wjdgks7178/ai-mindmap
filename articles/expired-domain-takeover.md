# 만료 도메인 탈취

> 만료 도메인 탈취는 **한때 신뢰해 허용 목록·스크립트 로딩에 넣어 둔 도메인이 만료된 뒤 제3자가 다시 등록해, 그 신뢰를 그대로 물려받아 악성 콘텐츠를 서빙하는 공격**이다.

## 쉽게 말하면
이사 간 옛 가게 주소를 우편물 수취지로 계속 써 두었는데, **새 주인이 그 가게를 인수해 우편물을 받아 본다**. 우리는 그 주소가 안전한 곳이라 믿고 계속 편지를 보내고 있다.

## 자세히
(Scott Helme 블로그 "netdna-ssl.com takeover" 직접 읽음, 2026-12-12. 검색 결과 요약은 사실 확인용으로만 보조 사용.)
- **사례(netdna-ssl.com)**: MaxCDN의 자산 도메인으로 WP Engine "Legacy Network"가 JS·CSS·폰트·이미지를 서빙했다. MaxCDN은 2016년 StackPath에 인수, 2022년 말 브랜드 폐지, **2023년 말 StackPath CDN 중단**, 이후 도메인이 만료되어 **2025년 7월 24일 재등록**됐다. 새 소유자는 광고 수익화 태그가 붙은 인스타그램 다운로더 페이지를 운영한다.
- **와일드카드 위험**: 새 소유자가 `*.wpengine.netdna-ssl.com` 와일드카드 DNS를 가져, 임의 호스트명이 그 인프라로 해석된다. 깊은 자산 호스트명은 인증서가 커버하지 않아 TLS가 실패하지만, 인증서 발급은 **스위치 하나**라서 켜는 순간 참조 사이트에서 공격자 JS가 실행될 수 있다고 경고한다.
- **영향 범위**: 해당 URL을 참조하는 사이트·테마·DB, 당시 GitHub 파일 약 **4,000개**(mozilla/webxr-polyfill, Kong, Nextcloud 등), Cloudflare Radar 상위 2만 위 안의 트래픽. 2024년 6월 polyfill.io 사건과 비교되지만 이 도메인은 아직 **휴면 상태라 고칠 시간이 있다**고 평가.
- **권고(글)**: ① 코드·DB에서 해당 도메인 참조 **감사 후 제거/자체 호스팅** ② **[SRI](#subresource-integrity)** 적용(폰트·이미지는 해당 안 됨) ③ `script-src`·`font-src`·`connect-src`를 좁히고 `report-uri/report-to`로 탐지 ④ 잊힌 **DNS 의존성** 점검.
- **CSP와의 관계**: 허용 목록에 그 도메인이 있으면 CSP는 새 주인의 코드를 막지 못한다. 그래서 [엄격 CSP(nonce·해시)](#strict-csp-nonce)와 [허용 목록 위생](#csp-allowlist-hygiene)이 중요하다.

## 그림으로 보기
```mermaid
flowchart LR
  A["서비스 종료·도메인 만료"] --> B["제3자가 재등록"]
  B --> C["옛 참조·허용 목록이 여전히 도메인을 신뢰"]
  C --> D["악성 스크립트 로드 가능"]
```
```mermaid
flowchart TD
  D1["참조 감사·제거"] --> S["방어"]
  D2["SRI 해시"] --> S
  D3["엄격 CSP + 보고"] --> S
  D4["도메인 만료 모니터링"] --> S
```

## 예시
- AI 챗 UI가 옛 CDN 폰트·아이콘 URL을 계속 참조하고 CSP에 그 도메인이 허용돼 있다면, 도메인이 재등록되는 순간 위험 지점이 된다.
- 분기마다 CSP 허용 도메인 목록의 WHOIS 만료일과 소유자를 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 만료 도메인 탈취 | 만료된 도메인을 재등록해 신뢰를 승계 |
| 서브도메인 탈취 | 해지된 서비스를 가리키는 dangling DNS 이용 |
| [오픈 리다이렉트](#open-redirect) | 신뢰 도메인의 기능을 악용 |
| 공급망 공격 | 의존 코드·인프라를 노리는 큰 범주 |

## 더 읽을거리
- [A dead CDN, a wildcard and an attack waiting to happen — Scott Helme](https://scotthelme.co.uk/a-dead-cdn-a-wildcard-and-an-attack-waiting-to-happen-the-netdna-ssl-com-takeover/) — 타임라인·와일드카드 위험·권고, 직접 읽음.
