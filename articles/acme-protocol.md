# ACME 프로토콜

> ACME는 웹 서버가 **도메인 소유를 증명하고 TLS 인증서를 자동으로 발급·갱신받는** 프로토콜이다. Let's Encrypt가 대표적으로 쓰며, 증명 방식(챌린지)으로 HTTP-01, DNS-01, TLS-ALPN-01이 있다.

## 쉽게 말하면
도서관 대출증을 만들 때 "이 주소에 실제로 사는 사람인가"를 확인하려고 집으로 우편물을 보내는 것과 같다. ACME는 "이 도메인의 주인이 맞는가"를 확인하려고 도메인에 표식(파일이나 DNS 기록)을 두게 하고 그것이 보이면 인증서를 준다.

## 자세히
Let's Encrypt의 챌린지 유형과 FAQ 문서(2026-12-15 열람)를 확인했다. ACME의 표준 문서 번호(RFC)는 이 문서에서 확인하지 못했다.
- **HTTP-01**: 가장 흔하다. ACME 클라이언트가 웹 서버의 포트 80, 경로 `/.well-known/acme-challenge/`에 토큰 파일을 둔다. 자동화가 쉽고 CNAME 도메인·IP 주소에도 동작하지만 **와일드카드 인증서는 발급할 수 없다.**
- **DNS-01**: 클라이언트가 `_acme-challenge.<도메인>`에 **TXT 레코드**를 만든다. **와일드카드 인증서를 지원하는 유일한 방식**이며 인터넷에 노출되지 않은 서버에도 쓸 수 있다. 단 DNS 공급자 API 접근 권한이 필요해 웹 서버에 보관하는 것이 위험하고, IP 주소 검증은 안 된다.
- **TLS-ALPN-01**: 포트 443에서 TLS와 사용자 지정 ALPN 프로토콜로 검증(RFC 8737). 80 포트를 못 쓸 때 유용하지만 클라이언트 지원이 제한적이고 대형 호스팅 사업자용에 가깝고 와일드카드는 불가.
- **인증서 수명**: Let's Encrypt 기본 인증서는 **90일**, 신청하면 **6일**짜리 단기 인증서도 있다(수명은 조정 불가). **90일 인증서는 60일마다, 6일 인증서는 3일마다 갱신**하라고 권고하고, 트래픽 몰림을 피하려고 ACME 클라이언트가 **무작위 시각**에 정기 갱신을 하길 요청한다.
- **자동화가 핵심**: 수명이 짧아 사람이 수동으로 갱신하기보다 클라이언트(certbot 등)가 자동 갱신하고, 만료 점검([만료 점검](#cert-expiry-monitoring))으로 실패를 감시한다.
- **DNS와의 관계**: DNS-01은 [TXT 레코드](#txt-record-verification)로 소유를 증명한다. 사용하는 DNS 공급자의 API 권한은 최소 범위로 쓴다.
- 한계: 챌린지 방식마다 요건이 다르므로 서버 환경(포트, 와일드카드 필요, DNS API 가능 여부)에 맞춰 고른다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as ACME 클라이언트
  participant CA as 인증 기관
  participant D as 도메인(서버·DNS)
  C->>CA: 인증서 주문(도메인)
  CA-->>C: 챌린지 토큰
  C->>D: 토큰 배치(파일 또는 TXT)
  CA->>D: 토큰 확인
  CA-->>C: 인증서 발급
```
```mermaid
flowchart TD
  Q["어떤 챌린지?"] --> W{"와일드카드 필요?"}
  W -->|"예"| D["DNS-01"]
  W -->|"아니오"| P{"80 포트 사용 가능?"}
  P -->|"예"| H["HTTP-01"]
  P -->|"아니오"| T["TLS-ALPN-01 또는 DNS-01"]
```

## 예시
```sh
certbot certonly --webroot -w /var/www/html -d example.com   # HTTP-01
certbot certonly --manual --preferred-challenges dns -d "*.example.com"  # DNS-01(와일드카드)
```
- 단기 인증서 도입 시 갱신 주기를 3일마다로 바꾸고 자동 갱신 실패 알림을 반드시 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ACME | 인증서 자동 발급·갱신 프로토콜 |
| HTTP-01 | 80 포트 파일로 증명, 와일드카드 불가 |
| DNS-01 | TXT 레코드로 증명, 와일드카드 가능 |
| [HTTPS·TLS 기초](#https-tls-basics) | 인증서가 쓰이는 보안 연결의 상위 개념 |

## 더 읽을거리
- [Challenge Types (Let's Encrypt)](https://letsencrypt.org/docs/challenge-types/) — HTTP-01·DNS-01·TLS-ALPN-01.
- [Let's Encrypt FAQ](https://letsencrypt.org/docs/faq/) — 인증서 수명과 갱신 권고.
