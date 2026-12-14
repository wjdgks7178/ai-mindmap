# DNS 레코드 종류

> DNS 레코드는 **도메인 이름에 붙는 정보 한 줄**이다. A는 IP 주소, CNAME은 다른 이름으로 가는 별칭, MX는 메일 서버, TXT는 문자 정보(소유 인증 등), NS는 담당 네임서버를 가리킨다.

## 쉽게 말하면
전화번호부의 항목 종류와 같다. 이름 옆에 "집 전화"(A), "이 사람은 ○○ 씨와 같은 번호"(CNAME), "우편물은 이 주소로"(MX), "메모"(TXT)가 적혀 있다.

## 자세히
RFC 1034와 MDN 도메인 이름 문서를 확인했다.
- **도메인 구조**: 점으로 나뉜 라벨을 **오른쪽에서 왼쪽**으로 읽는다. `developer.mozilla.org`에서 `org`=TLD, `mozilla`=SLD, `developer`=서브도메인. 라벨은 1~63자, 영문·숫자·하이픈(처음·끝 하이픈 불가).
- **A**: 호스트 이름 → 32비트 IP 주소(IPv4). (AAAA는 IPv6로 일반적 지식)
- **NS**: 도메인의 **권한 있는 네임서버**를 지정.
- **CNAME**: 별칭 → **정식 이름(canonical name)**. 규칙: CNAME이 있는 노드엔 **다른 데이터가 없어야** 한다(별칭과 정식 이름의 데이터가 달라지지 않게). 조회 서버는 CNAME을 만나면 정식 이름으로 다시 질의한다. 체인은 따라가고 루프는 오류.
- **MX**: 도메인의 **메일 교환 서버**와 선호도 값(**낮을수록 우선**).
- **TXT**: 임의의 문자 정보. 도메인 소유 증명, 메일 인증 설정에 흔히 쓰임(이 글에서 구체 형식은 확인하지 않음).
- 실제 흐름: 브라우저가 로컬 캐시 확인 → 없으면 DNS 서버에 질의 → IP를 받아 접속.
- 바이브코딩 배포 시: 호스팅 서비스가 안내하는 레코드(A 또는 CNAME)를 도메인 관리 화면에 그대로 등록한다.

## 그림으로 보기
```mermaid
flowchart LR
  B["브라우저: mozilla.org?"] --> C["로컬 캐시"]
  C -->|"없음"| D["DNS 서버"]
  D --> IP["IP 주소 응답"]
  IP --> W["웹 서버 접속"]
```
```mermaid
flowchart TD
  R["레코드"] --> A["A: IP"]
  R --> CN["CNAME: 별칭"]
  R --> MX["MX: 메일 서버"]
  R --> TX["TXT: 문자 정보"]
  R --> NS["NS: 네임서버"]
```

## 예시
- `www.example.com CNAME example.github.io` → 정적 사이트 호스팅에 연결.
- `example.com MX 10 mail.example.com` → 메일 수신 서버.
- 문제 해결: 사이트가 안 열리면 A/CNAME이 맞는지부터 `nslookup`·`dig`로 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| A | 이름 → IP 직접 |
| CNAME | 이름 → 다른 이름 |
| MX | 메일 전용 |
| [도메인과 DNS](#domain-dns) | 상위 개념 |

## 더 읽을거리
- [What is a domain name (MDN)](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_domain_name) — 구조와 조회.
- [RFC 1034](https://datatracker.ietf.org/doc/html/rfc1034) — 레코드·CNAME 규칙.
