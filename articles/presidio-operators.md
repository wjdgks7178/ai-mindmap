# Presidio 연산자

> Presidio Anonymizer는 탐지된 개인정보를 **replace, redact, mask, hash, encrypt, custom** 연산자로 처리한다. 복원이 필요하면 `decrypt`를 쓴다.

## 쉽게 말하면
탐지된 이름표를 다른 글자로 바꾸거나(replace), 지우거나(redact), 일부만 가리거나(mask), 해시로 바꾸거나, 열쇠로 잠그는(encrypt) 방식을 고르는 것이다.

## 자세히
(Presidio Anonymizer 문서 직접 확인.)
- **replace**: `new_value`로 교체, 없으면 `<PHONE_NUMBER>`처럼 엔티티 타입. **redact**: 완전 제거(매개변수 없음). **mask**: `chars_to_mask`, `masking_char`, `from_end`로 일부 문자를 가림. **hash**: `sha256`(기본)·`sha512`, **솔트**가 없으면 엔티티마다 무작위 솔트. **encrypt**: 키로 암호화. **custom**: 문자열을 반환하는 람다.
- 복원: `decrypt`는 암호화에 쓴 **같은 키**가 필요.
- 기본: anonymizers 맵이 비었거나 `DEFAULT` 키가 없으면 모든 엔티티를 `replace`로 처리.
- 예: `chars_to_mask: 4, masking_char: "*", from_end: true` → 전화번호의 마지막 4자리를 `*`로.

## 그림으로 보기
```mermaid
flowchart TD
  D["탐지된 PII"] --> O{"연산자"}
  O --> R["replace/redact"]
  O --> M["mask"]
  O --> H["hash"]
  O --> E["encrypt (복원 가능)"]
```

## 예시
LLM 게이트웨이 로그: 이메일은 hash, 전화번호는 mask, 주민번호는 redact로 정책화.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| redact | 완전 제거 |
| mask | 일부만 가림 |
| encrypt | 복원 가능 |

## 더 읽을거리
- [Presidio: Anonymizer](https://presidio.dataprivacystack.org/anonymizer/) — 직접 읽음.
