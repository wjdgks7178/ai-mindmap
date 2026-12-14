# HMAC 서명 검증

> 웹훅을 받을 때 **정말 그 서비스가 보낸 요청인지** 확인하는 방법. 보낸 쪽이 비밀 키와 본문으로 HMAC-SHA256 서명을 만들어 헤더에 싣고, 받는 쪽이 같은 계산을 해서 맞는지 비교한다.

## 쉽게 말하면
편지에 "우리만 아는 도장"을 찍는 것과 같다. 도장 문양은 비밀 도장이 있어야 만들 수 있으므로, 문양이 맞으면 진짜 보낸 사람이고 내용도 중간에 바뀌지 않았다는 뜻이다.

## 자세히
GitHub와 Stripe 공식 문서를 확인했다.
- **GitHub**: 웹훅에 임의의 고엔트로피 **비밀 토큰**을 설정. GitHub가 본문을 비밀로 HMAC-SHA256 한 값을 `X-Hub-Signature-256: sha256=...` 헤더로 보낸다(구형 SHA-1 `X-Hub-Signature`는 쓰지 않음). 받는 쪽은 **원본(raw) 본문**으로 같은 값을 계산해 `sha256=` 를 붙여 비교한다. 비교는 **일정 시간 비교**(Node `crypto.timingSafeEqual`, Python `hmac.compare_digest`)를 쓴다. 문서의 테스트 벡터: 비밀 `It's a Secret to Everybody`, 본문 `Hello, World!` → `757107ea…3e17`.
- **Stripe**: `Stripe-Signature` 헤더에 `t=<타임스탬프>`와 `v1=<서명>`(비밀 교체 중엔 여러 개). 서명 대상은 `"<t>.<원본 본문>"`. `v1`만 사용하고 다른 방식(`v0` 등)과 디버그 항목(`secret`, `destination`, `payload`)은 검증에 쓰지 않는다. 타임스탬프 허용 오차는 라이브러리 기본 **5분**(0으로 두면 최신성 검사가 꺼짐) → 재전송(replay) 공격 방지.
- **공통 주의**: 프레임워크가 본문을 파싱·재직렬화하면 서명이 틀어진다 → 원본 본문 그대로 검증. 비밀 키는 코드에 넣지 말고 환경 변수로. 주기적으로 교체. 프록시·로드밸런서가 본문·헤더를 바꾸지 않는지 확인.
- Stripe는 IP 허용 목록도 함께 쓰길 권한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant S as 서비스(Stripe·GitHub)
  participant R as 내 서버
  S->>R: POST 본문 + 서명 헤더
  R->>R: 원본 본문 + 비밀 키로 HMAC 계산
  R->>R: 일정 시간 비교, 타임스탬프 확인
  R-->>S: 일치: 2xx / 불일치: 거부
```
```mermaid
flowchart TD
  V["검증 실패"] --> A["본문이 변형되었나(파싱·프록시)"]
  V --> B["올바른 비밀 키인가"]
  V --> C["서명 헤더 이름·알고리즘 맞나"]
```

## 예시
```python
import hmac, hashlib
expected = "sha256=" + hmac.new(SECRET, raw_body, hashlib.sha256).hexdigest()
ok = hmac.compare_digest(expected, request.headers["X-Hub-Signature-256"])
```
- 바이브코딩으로 결제 웹훅을 만들 때 AI가 서명 검증을 빼먹기 쉬우니 "서명 검증과 타임스탬프 확인이 있는지" 꼭 점검한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| HMAC 서명 | 비밀 키 공유로 진위·무결성 확인 |
| 암호화 | 내용을 숨김. 서명은 숨기지 않음 |
| IP 허용 목록 | 보낸 곳 주소로 거름. 서명과 병행 |
| [웹훅](#webhook) | 상위 개념 |

## 더 읽을거리
- [Validating webhook deliveries (GitHub Docs)](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) — 헤더·비교 방법.
- [Webhooks (Stripe Docs)](https://docs.stripe.com/webhooks) — 서명 형식·허용 오차.
