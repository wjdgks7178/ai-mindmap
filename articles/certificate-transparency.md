# 인증서 투명성 로그

> **인증서 투명성(Certificate Transparency, CT)**은 HTTPS 인증서가 발급될 때마다 그 사실을 **누구나 조회할 수 있는 공개 장부(로그)**에 남기게 해서, 잘못 발급된 인증서를 찾아내는 체계다.

## 쉽게 말하면
등기소가 모든 계약을 공개 장부에 적는 것과 같다. 누가 내 도메인 이름으로 몰래 인증서를 받아도, 장부에 반드시 흔적이 남으므로 도메인 주인이 장부를 훑어 "내가 안 받았는데?" 하고 알아챌 수 있다.

## 자세히
(certificate.transparency.dev "How CT works" 확인)
- **로그**: 독립 운영되는 **추가 전용(append-only)** 공개 장부. 인증서를 넣을 수는 있어도 삭제·수정·소급 삽입은 못 한다. **머클 트리**(리프=인증서 해시, 부모=자식 해시)의 루트에 서명한 것이 **STH(Signed Tree Head)**다.
- **사전 인증서(precertificate)와 SCT**: CA가 실제 인증서와 같은 내용에 "브라우저가 거부하는 poison 확장"을 붙인 사전 인증서를 로그에 제출하면, 로그가 즉시 **SCT(Signed Certificate Timestamp)**를 돌려준다. SCT는 "최대 병합 지연(보통 24시간) 안에 포함시키겠다"는 약속이다. CA는 이 SCT를 인증서의 X.509v3 확장에 넣어 발급한다(OCSP 스테이플링·TLS 확장 방식도 있으나 드묾). 서버는 TLS 핸드셰이크에서 그대로 전달하므로 서버 수정이 필요 없다.
- **모니터**: 로그들을 주기적으로 살펴 일관성을 검사하고 수상한 인증서를 찾는 서버. 기업·구독 서비스·개인이 운영하며, 도메인 소유자가 자기 도메인 인증서를 감시하는 데 쓴다.
- **브라우저 정책**: Chrome·Safari는 CT를 강제하며, 인증서 수명에 따라 **SCT를 최소 2개** 요구한다(구체 수·로그 선택은 정책이 정함).
- **서브도메인과의 관계**: 로그는 공개이므로 발급받은 호스트 이름(예: `internal-admin.example.com`)이 그대로 노출된다. 공격자도 이를 보고 서브도메인을 수집한다(일반 지식). → [서브도메인 탈취](#subdomain-takeover) 점검 시 목록 출처로도 쓴다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as CA
  participant L as CT 로그
  participant S as 웹 서버
  participant B as 브라우저
  C->>L: 사전 인증서 제출
  L-->>C: SCT 반환
  C->>S: SCT가 든 인증서 발급
  B->>S: HTTPS 접속
  S-->>B: 인증서 + SCT
  B->>B: SCT 2개 이상인지 검증
```
```mermaid
flowchart LR
  CA["CA 발급"] --> LOG["공개 로그: 머클 트리"]
  LOG --> MON["모니터"]
  MON --> OWN["도메인 주인 알림"]
```

## 예시
- 도메인 주인이 CT 검색 서비스(crt.sh 등)나 모니터 알림에 자기 도메인을 등록해 두면, 모르는 인증서가 발급될 때 바로 알 수 있다.
- 새 서비스 배포 후 `example.com`으로 검색해 내가 받은 인증서가 로그에 올라갔는지 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CT 로그 | 발급 **기록**을 공개. 발급 자체를 막지는 않음 |
| CA | 인증서를 만드는 기관 |
| [HTTPS와 인증서](#https-tls-basics) | 인증서 자체의 역할 |
| OCSP | 인증서 **폐지** 여부 확인 |

## 더 읽을거리
- [How CT works](https://certificate.transparency.dev/howctworks/) — 로그·SCT·모니터 설명.
- [crt.sh](https://crt.sh/) — CT 로그 검색 서비스(이 실행에서는 접속 실패, 존재만 언급).
