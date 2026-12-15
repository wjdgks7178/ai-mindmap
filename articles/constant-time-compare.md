# 일정 시간 비교

> 일정 시간 비교(constant-time comparison)는 서명·토큰 같은 비밀 값을 비교할 때 **어디서 달라졌는지와 상관없이 비교에 걸리는 시간이 같게** 만드는 방식이다. 일반 `==` 비교는 첫 불일치에서 멈춰 시간 차이로 정보가 새는 타이밍 공격이 가능하다.

## 쉽게 말하면
금고 비밀번호 다섯 자리를 한 자리씩 맞춰 보는 자물쇠가 있다고 하자. 첫 자리가 틀리면 즉시 "틀림"을 알려 주고 맞으면 약간 더 오래 생각한다면, 걸리는 시간만 재도 어느 자리까지 맞았는지 알아낼 수 있다. 일정 시간 비교는 맞든 틀리든 항상 같은 시간이 걸리게 한다.

## 자세히
Python 공식 문서 `hmac.compare_digest`와 검색 요약(2차 블로그)으로 확인했다.
- **문제**: 일반 문자열 비교는 처음 다른 바이트에서 중단된다. 공격자가 많은 요청을 보내 응답 시간을 재면 앞쪽 몇 바이트가 맞았는지 알아내 **서명을 바이트 단위로 복원**할 수 있다는 설명이 있다(2차 자료; 현실의 악용 난이도는 환경에 따라 다르다).
- **Python 공식 문서**: `hmac.compare_digest(a, b)`는 `a == b`와 같은 결과를 돌려주되 "**내용에 따른 단축(short-circuit)을 피하는 방식**으로 타이밍 분석을 막도록 설계"되어 암호용으로 적합하다. `a`와 `b`는 **같은 타입**이어야 하며 ASCII 전용 `str`(예: `HMAC.hexdigest()`) 또는 바이트류다. 길이가 다르거나 오류가 나면 이론상 **타입·길이 정보**는 시간으로 드러날 수 있으나 **값은 아니다**. 3.3에 추가, 3.10부터 가능하면 OpenSSL의 `CRYPTO_memcmp()`를 쓴다.
- **다른 언어**(검색 요약): Node.js `crypto.timingSafeEqual`(길이가 다르면 예외를 던지므로 길이 처리 필요), Java `MessageDigest.isEqual`, Go `hmac.Equal`, PHP `hash_equals`. 자세한 인자·길이 동작은 각 언어 공식 문서로 확인한다.
- **원칙**: 직접 일정 시간 비교를 구현하지 말고 **표준 라이브러리 함수**를 쓴다. 구현이 미묘해 타이밍 누출이 다시 생기기 쉽다는 경고가 반복된다.
- **웹훅 서명과의 관계**: Stripe 문서는 수동 검증의 4단계에서 기대 서명과 모든 `v1` 서명을 **일정 시간 문자열 비교**로 비교하라고 한다([재전송과 타임스탬프](#replay-attack-timestamp)).
- **적용 대상**: HMAC 서명, API 토큰, 세션 ID, 비밀번호 해시 비교 등 공격자가 값을 추측해 볼 수 있는 모든 비밀 비교.

## 그림으로 보기
```mermaid
flowchart LR
  A["일반 == 비교"] --> B["첫 불일치에서 즉시 종료"]
  B --> C["시간 차이로 맞은 앞부분 추정"]
  D["compare_digest"] --> E["내용과 무관한 시간"]
  E --> F["추정 어려움"]
```
```mermaid
flowchart TD
  V["서명 검증"] --> H["HMAC 계산"]
  H --> CT["일정 시간 비교"]
  CT --> TS["타임스탬프 허용 오차 확인"]
```

## 예시
```python
import hmac, hashlib
expected = hmac.new(secret, signed_payload, hashlib.sha256).hexdigest()
if hmac.compare_digest(expected, received_hex):   # 둘 다 str(ASCII)
    ...
```
- AI가 생성한 웹훅 코드에서 `if signature == expected:`가 보이면 `hmac.compare_digest`로 바꾸도록 코드 리뷰에서 짚는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 일반 `==` | 내용에 따라 걸리는 시간이 다름 |
| 일정 시간 비교 | 내용과 무관한 비교 시간 |
| 해시 | 값을 요약하는 함수(비교 방식과 별개) |
| [HMAC 서명 검증](#signature-verification-hmac) | 이 비교가 쓰이는 대표 장면 |

## 더 읽을거리
- [hmac — Python 공식 문서](https://docs.python.org/3/library/hmac.html) — compare_digest 설명.
- [Timing Attacks and Constant-Time Comparison Guide](https://nhimg.org/timing-attacks-and-constant-time-comparison-guide) — 언어별 함수(2차).
- [Receive Stripe events in your webhook endpoint](https://docs.stripe.com/webhooks#verify-manually) — 웹훅 서명 검증 절차.
