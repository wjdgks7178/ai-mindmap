# PII 마스킹 vs 차단

> 게이트웨이에서 개인정보가 발견되면 **가려서 통과시킬지(마스킹), 요청 자체를 막을지(차단)** 정책을 정해야 한다. Presidio는 마스킹용 연산자를 제공한다.

## 쉽게 말하면
우편물의 주소를 가려 보내는 것(마스킹)과 우편물을 돌려보내는 것(차단)의 차이다.

## 자세히
(Presidio Anonymizer 문서를 직접 읽었다.)
- 연산자: `replace`(대체값, 없으면 `<PHONE_NUMBER>` 같은 엔티티 타입), `redact`(제거), `mask`(`chars_to_mask`, `masking_char`, `from_end`), `hash`(sha256 기본, sha512, 솔트 없으면 엔티티마다 무작위 솔트), `encrypt`(키), `custom`(람다).
- 복원: `decrypt`는 같은 키가 필요하다.
- 기본: anonymizers 맵이 비어 있거나 `DEFAULT`가 없으면 모든 엔티티를 `replace`로 처리.
- 정책 선택(일반 원칙): 단순 질의는 마스킹 후 통과, 민감 범주(주민번호·건강)는 차단하거나 사내 모델로만 라우팅. 일관성이 필요하면 `hash`에 **일정한 솔트**를 쓰되 솔트는 128비트 이상, 처리 후 폐기를 권장(문서).

## 그림으로 보기
```mermaid
flowchart TD
  P["프롬프트"] --> D["PII 탐지"]
  D --> C{"정책"}
  C -->|마스킹| M["가려서 LLM 호출"]
  C -->|차단| B["요청 거부·안내"]
```

## 예시
```python
# 개념 예: 전화번호 뒤 4자리 마스킹
OperatorConfig("mask", {"chars_to_mask": 4, "masking_char": "*", "from_end": True})
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 마스킹 | 업무 연속성 ↑, 잔존 위험 |
| 차단 | 안전 ↑, 사용성 ↓ |

## 더 읽을거리
- [Presidio: Anonymizer](https://presidio.dataprivacystack.org/anonymizer/) — 직접 읽음.
