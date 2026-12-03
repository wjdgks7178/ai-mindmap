# Merchant of Record 정산

> **Merchant of Record(MoR)**는 거래에서 **법적인 판매자 역할**을 맡아 청구·세금·환불·분쟁을 처리하는 중개자다. 크롤링 과금에서는 Cloudflare 같은 사업자가 크롤러에게 대신 청구하고 게시자에게 모아서 분배한다.

## 쉽게 말하면
백화점 입점 상점을 떠올리자. 손님은 백화점 계산대에서 결제하고 영수증에는 백화점이 찍힌다. 세금·환불·카드 분쟁은 백화점이 처리하고, 정산일에 수수료를 뗀 돈을 상점에 보낸다. 크롤러가 수천 개 사이트에 각각 돈을 내는 대신 중개자 한 곳에만 내면 되는 구조다.

## 자세히
- **MoR의 정의(결제 가이드 직접 읽음, 2차 자료)**: 거래의 법적 판매자로 인보이스에 나타나고, 판매세·VAT·GST를 걷어 납부하며, 환불·차지백·분쟁과 사기 심사, 결제 문의 응대를 맡는다. 상품 자체나 지원, 판매자 본인 소득세는 맡지 않으며 수수료를 받는다. 기본 설정의 Stripe 같은 **결제 처리업체**에서는 판매자가 계속 법적 판매자지만, Paddle·Lemon Squeezy·Stripe Managed Payments는 MoR로서 세금·분쟁 업무를 넘겨받는 대신 수수료가 높다(가이드가 든 예: Paddle 5%+50센트, Stripe 2.9%+30센트, Managed Payments는 카드 수수료에 3.5% 추가. 수치는 바뀌므로 각사에서 확인).
- **Cloudflare pay per crawl의 MoR 역할(공식 문서 직접 읽음, 비공개 베타)**: 문서는 Cloudflare가 pay per crawl의 **Merchant of Record이자 기술 인프라**라고 쓴다. 사이트 소유자는 **존(zone)별 가격**을 정하고, 크롤러는 헤더로 결제 의사를 보여 200을 받거나 가격이 담긴 402를 받는다. WAF·봇 관리로 차단한 크롤러는 과금 규칙보다 **차단이 우선**한다. 문서에는 Stripe·청구·지급 방식의 세부가 없다.
- **검색 요약(2차 보도, 직접 확인 못 함)**: Cloudflare가 크롤러의 과금 이벤트를 모아 청구하고 게시자에게 **합쳐서 지급**한다는 서술, 게시자가 Stripe Connect 계정을 만들어야 한다는 서술, 최소 가격 $0.001 같은 서술이 있다. 정확성은 미확인이므로 **주장**으로 둔다.
- **왜 중개자가 필요한가(해석)**: 크롤러는 수만 개 사이트와 개별 계약·결제를 할 수 없고, 게시자는 크롤러별 청구·세금 처리를 할 수 없다. 중개자가 **한 번의 청구·한 번의 정산**으로 묶으면 거래 비용이 준다. 반면 중개자 수수료, 한 업체 종속(lock-in), 가격·지급 정보의 불투명이 위험이다.
- **MoR가 맞지 않는 경우(가이드)**: 마켓플레이스·여러 판매자 플랫폼, 사람이 개입하는 서비스, 고매출·저마진, 종속을 감당할 수 없는 경우.

## 그림으로 보기
```mermaid
flowchart LR
  C1["크롤러 A"] --> M["중개자 MoR<br/>청구·세금·분쟁"]
  C2["크롤러 B"] --> M
  M --> P1["게시자 1"]
  M --> P2["게시자 2"]
  M -.->|"수수료"| F["중개자 수익"]
```
```mermaid
flowchart TD
  A["크롤러 요청"] --> B{"차단 규칙?"}
  B -->|"예"| X["접근 불가<br/>차단이 과금보다 우선"]
  B -->|"아니오"| C{"가격 동의?"}
  C -->|"예"| D["200 + 과금 기록"]
  C -->|"아니오"| E["402 + 가격"]
  D --> F["합산 청구 → 게시자에게 지급"]
```

## 예시
| 구조 | 판매자(법적) | 세금·분쟁 |
|---|---|---|
| 결제 처리업체(Stripe 기본) | 게시자 본인 | 게시자 |
| MoR(Paddle 등) | 중개자 | 중개자 |
| Cloudflare pay per crawl | Cloudflare(MoR) | Cloudflare |
- 교육 소재: "백화점 입점" 비유로 직접 계약·결제와 중개 정산의 장단점을 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MoR | 법적 판매자로서 세금·분쟁 담당 |
| 결제 처리업체 | 결제만 대행, 판매자가 법적 책임 |
| [Cloudflare pay per crawl](#cloudflare-pay-per-crawl) | MoR 방식의 크롤 과금 서비스 |
| [HTTP 402](#http-402-payment-required) | 결제 필요 신호. 실제 정산은 MoR가 담당 |

## 더 읽을거리
- [Pay per crawl 문서 (Cloudflare)](https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/what-is-pay-per-crawl/) — MoR 역할·차단 우선순위(직접 읽음).
- [What is a merchant of record? (Payments Playbook)](https://payments-playbook.com/guides/what-is-a-merchant-of-record) — MoR의 정의·책임·선택 기준(직접 읽음, 수수료는 변동).
