# HTTP Message Signatures

> **RFC 9421(2024년 2월)**이 정한, HTTP 요청·응답의 **일부 구성요소에 전자서명을 붙이는 표준**이다. 크롤러가 "나는 이 키의 주인이다"를 요청마다 증명하는 Web Bot Auth의 바탕이 된다.

## 쉽게 말하면
편지 봉투 위에 "받는 사람 주소와 보낸 날짜"를 적고 그 위에 인감을 찍는 것과 같다. 받는 쪽은 인감이 진짜인지, 주소가 중간에 바뀌지 않았는지 확인한다. 편지 전체가 아니라 **내가 정한 몇 줄만** 서명한다는 점이 포인트다.

## 자세히
(RFC 9421 본문 앞 10만 자와 Cloudflare Web Bot Auth 블로그를 직접 읽음. RFC의 Ed25519 예제 부록은 읽지 못했다.)
- **무엇을 서명하나(RFC)**: 서명하는 쪽이 **덮을 구성요소(covered components)**를 고른다. 소문자 헤더 이름이나 `@method`·`@path`·`@authority`·`@status` 같은 **파생 구성요소**(이름이 `@`로 시작)다. 중간에서 메시지가 변형되거나 서명자가 일부만 볼 때도 쓸 수 있게 설계됐다.
- **서명 베이스**: 서명자와 검증자는 각자 구성요소와 값으로 같은 정형 문자열(마지막 줄이 `@signature-params`)을 만든다. 두 베이스가 같아야 검증이 성공한다.
- **헤더 두 개**: `Signature-Input`은 덮은 목록과 매개변수를 라벨 아래에 담고, `Signature`는 같은 라벨로 서명 값을 담는다.
- **매개변수**: `created`(생성 UNIX 시각, 권장), `expires`(이후엔 거부), `nonce`(1회용 난수), `alg`(IANA 등록 알고리즘), `keyid`(검증 키 식별자), `tag`(응용 전용 표지).
- **Web Bot Auth에서의 쓰임(Cloudflare 블로그, 2025-05-15)**: 에이전트가 요청 대상 출처(`@authority`)와 `signature-agent`를 서명해 `Signature-Input`(유효 구간 `created`·`expires`, `keyid`는 JWK 지문(RFC 7638), `tag="web-bot-auth"`)과 `Signature`를 붙인다. `Signature-Agent` 헤더는 공개 키 디렉터리 위치(예: 구글 검색 크롤러, OpenAI Operator 도메인)를 알려 준다. 출처(Cloudflare 프록시 또는 사이트 서버)가 서명을 검증한다. 블로그는 키 디렉터리 형식을 IETF 초안으로 링크하며, 블로그 문장이 공개 키로 서명한다고 쓴 부분은 서명은 개인 키로 한다는 점에서 부정확하다.
- **의미와 한계(해석)**: 서명은 "이 요청이 그 키를 가진 쪽에서 왔다"는 **신원**을 증명할 뿐, 그 크롤러가 **약속을 지키는지**는 말하지 않는다. 또 키 배포·등록·폐기를 누가 관리하느냐가 운영의 어려운 부분이다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant B as 봇(서명자)
  participant D as 키 디렉터리
  participant S as 서버(검증자)
  B->>B: 구성요소로 서명 베이스 만들고 개인 키로 서명
  B->>S: 요청 + Signature-Input + Signature + Signature-Agent
  S->>D: 공개 키 조회
  D-->>S: 공개 키
  S->>S: 같은 서명 베이스로 검증
  S-->>B: 200 또는 4xx
```
```mermaid
flowchart LR
  C["덮을 구성요소<br/>@authority · signature-agent"] --> Base["서명 베이스"]
  P["매개변수<br/>created · expires · keyid · tag"] --> Base
  Base --> Sig["서명 값"]
```

## 예시
```
Signature-Agent: signer.example.com
Signature-Input: sig=("@authority" "signature-agent"); created=1700000000; expires=1700011111; keyid="ba3e64=="; tag="web-bot-auth"
Signature: sig=abc==
```
- 업무 장면: 사이트가 "서명이 유효하고 등록된 크롤러만 크롤링 요금 협상으로 보낸다"고 규칙을 짠다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| HTTP Message Signatures | 요청·응답 일부에 서명하는 범용 표준 |
| [Web Bot Auth](#web-bot-auth) | 위 표준으로 봇 신원을 증명하는 응용 |
| User-Agent 문자열 | 누구나 위조 가능한 자기 신고 |
| [HTTP 402](#http-402-payment-required) | 결제 필요를 알리는 응답 코드 |

## 더 읽을거리
- [RFC 9421: HTTP Message Signatures](https://www.rfc-editor.org/rfc/rfc9421.html) — 서명 베이스·헤더·매개변수(앞 10만 자 읽음).
- [Web Bot Auth (Cloudflare, 2025-05-15)](https://blog.cloudflare.com/web-bot-auth/) — 봇 신원 증명에의 적용(직접 읽음).
