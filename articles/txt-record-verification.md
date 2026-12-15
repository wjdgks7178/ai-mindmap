# TXT 레코드로 소유 인증

> TXT 레코드로 소유 인증은 서비스 제공자가 알려 준 **임의 문자열을 도메인의 DNS TXT 레코드로 게시**해, 그 도메인의 DNS를 관리할 수 있는 사람임을 증명하는 방식이다. 인증서 발급(ACME DNS-01)이 대표적 쓰임이다.

## 쉽게 말하면
"이 집 주인이 맞는지 확인하려고 현관에 이 쪽지를 붙여 주세요"라고 하는 것과 같다. 쪽지가 현관(DNS)에 붙어 있으면 그 집을 관리하는 사람이라고 인정한다.

## 자세히
Let's Encrypt 챌린지 유형 문서(2026-12-15 열람)에서 확인한 DNS-01을 중심으로 정리했다. 다른 서비스의 TXT 인증 문구와 이름 규칙은 서비스마다 다르다.
- **원리**: 인증자(서비스·인증 기관)가 값을 발급하고, 도메인 소유자가 그 값을 **DNS TXT 레코드**로 게시한다. 인증자가 DNS를 조회해 값을 확인하면 DNS 관리 권한이 있다고 판단한다. 웹 서버를 거치지 않고 DNS만 보므로 인터넷에 노출되지 않은 서버에도 쓸 수 있다.
- **ACME DNS-01**: 클라이언트가 `_acme-challenge.<도메인>` 이름에 **TXT 레코드**를 만든다. **와일드카드 인증서를 지원하는 유일한 방식**이다. 단점은 DNS 공급자 **API 접근 권한**이 필요하고 그 권한을 웹 서버에 두는 것이 위험하다는 점, 그리고 IP 주소는 검증할 수 없다는 점이다([ACME 프로토콜](#acme-protocol)).
- **다른 쓰임**(일반 지식, 이번에 출처 미확인): 이메일 SPF/DKIM/DMARC 정책, 서비스(검색 콘솔·클라우드·SaaS) 도메인 소유 확인에도 TXT 레코드를 쓴다.
- **운영 팁**(제안):
  1. 인증 후 임시 TXT를 정리해 DNS에 불필요한 기록을 남기지 않는다(필요한 서비스는 계속 유지해야 하는 경우도 있다).
  2. DNS API 토큰은 **해당 레코드만 수정할 수 있는 최소 권한**으로 만든다.
  3. 반영 지연(TTL, 전파)을 고려해 인증 요청 전에 TXT가 조회되는지 `dig TXT 이름`으로 확인한다.
  4. 도메인 소유 인증에 쓰인 TXT 값을 공개 저장소에 올리지 않는다(토큰성 값 포함).
- 한계: TXT 레코드는 DNS 관리 권한의 증명일 뿐 조직의 신원을 증명하지는 않는다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant S as 인증자(서비스·CA)
  participant O as 도메인 소유자
  participant D as DNS
  S->>O: 확인용 값 발급
  O->>D: TXT 레코드 게시(예: _acme-challenge)
  S->>D: TXT 조회
  D-->>S: 값 일치 → 소유 확인
```
```mermaid
flowchart TD
  T["TXT 인증"] --> A["DNS 권한이 있으면 가능"]
  T --> B["웹 서버 불필요"]
  T --> C["와일드카드 인증서(ACME DNS-01)"]
  T --> D["DNS API 토큰은 최소 권한"]
```

## 예시
```
_acme-challenge.example.com.  300  IN  TXT  "gfj9Xq...Rg85nM"
```
```sh
dig TXT _acme-challenge.example.com +short   # 게시 후 조회 확인
```
- 사내 서비스에서 와일드카드 인증서가 필요하면 DNS-01을 선택하고 DNS API 토큰을 별도 비밀로 안전하게 보관한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TXT 인증 | DNS 레코드 값으로 소유 증명 |
| HTTP 파일 인증 | 웹 서버의 파일로 증명(와일드카드 불가) |
| CNAME 인증 | 지정한 이름을 가리키게 해 증명하는 방식(서비스별) |
| [ACME](#acme-protocol) | TXT 인증을 쓰는 대표 프로토콜 |

## 더 읽을거리
- [Challenge Types (Let's Encrypt)](https://letsencrypt.org/docs/challenge-types/) — DNS-01과 와일드카드.
- [Let's Encrypt FAQ](https://letsencrypt.org/docs/faq/) — 인증서 수명과 갱신.
