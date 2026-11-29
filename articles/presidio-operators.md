# Presidio 연산자

> Microsoft Presidio가 찾아낸 개인정보(PII)를 어떻게 처리할지 정하는 규칙들이다. 대체(replace), 삭제(redact), 가리기(mask), 해시(hash), 암호화(encrypt), 사용자 함수(custom), 유지(keep)가 있고 되돌릴 수 있는지가 서로 다르다.

## 쉽게 말하면
서류 속 주민번호를 처리하는 방법이 여러 가지다. "(주민번호)"라는 스티커를 붙이기, 아예 오려 내기, 뒷자리 별표 치기, 도장 같은 고유 코드로 바꾸기, 자물쇠 달아 보관하기. 방법마다 나중에 원본을 되살릴 수 있는지, 같은 사람을 같은 코드로 이어 볼 수 있는지가 다르다.

## 자세히
(Presidio 공식 Anonymizer 문서를 직접 읽고, `presidio-anonymizer` 2.2.366을 설치해 아래 결과를 이 환경에서 직접 실행해 확인.)
- **연산자와 매개변수(공식 문서)**: `replace`(`new_value`, 없으면 `<PHONE_NUMBER>`처럼 개체 종류), `redact`(제거), `mask`(`chars_to_mask`, `masking_char`, `from_end`), `hash`(`hash_type` sha256 기본/sha512, `salt`), `encrypt`(`key`), `custom`(람다), `keep`(그대로), `surrogate_ahds`(Azure Health Data Services, 추가 설치 필요). 되돌리는 연산은 `decrypt` 하나뿐이다.
- **직접 실행 결과**: 입력 `My name is Bond, James Bond. Call 034453334 or mail bond@mi6.uk`에 이름·전화·이메일 위치를 지정해 적용했다.

| 연산자 | 결과(요약) |
|---|---|
| 기본(연산자 미지정) | `My name is <PERSON>, <PERSON>. Call <PHONE_NUMBER> or mail <EMAIL_ADDRESS>` |
| replace `[PII]` | `My name is [PII], [PII]. Call [PII] or mail [PII]` |
| redact | `My name is , . Call  or mail ` |
| mask(뒤 4자 `*`) | 전화 `03445****` |
| hash(솔트 없음) | 같은 이메일인데 실행마다 다른 64자 해시(두 번 실행해 값이 달랐음) |
| encrypt(키) | 이메일이 암호문으로 바뀜, `decrypt`로 `bond@mi6.uk` 복원 |

- **해시와 참조 무결성**: 솔트를 안 주면 매번 임의 솔트가 생겨 같은 값도 다른 해시가 된다(실행으로 확인). 같은 사람을 문서 사이에서 이어 보고 싶다면 일관된 솔트를 줘야 한다(공식 문서; 솔트 길이는 16바이트 이상을 강제).
- **암호화 복원 시 주의**: 복호화할 때는 암호화한 개체만 대상으로 해야 한다. 암호화하지 않은 개체까지 `decrypt`를 적용하면 오류가 났다(직접 확인).
- **선택 가이드(제안)**: 라벨러에게 보낼 데이터는 replace(개체 종류 유지, 라벨링에 문맥이 필요할 때) 또는 redact. 같은 인물 추적이 필요하면 일관 솔트 hash. 나중에 원본 복원이 꼭 필요하면 encrypt와 안전한 키 보관. 어떤 연산자도 탐지가 틀리면 소용없다([라벨링 전 마스킹](#mask-before-labeling)).

## 그림으로 보기
```mermaid
flowchart LR
  T["텍스트"] --> A["Analyzer: PII 위치 탐지"] --> O["Anonymizer 연산자"] --> R["비식별 텍스트"]
  O --> RP["replace"]
  O --> RD["redact"]
  O --> MK["mask"]
  O --> HS["hash"]
  O --> EN["encrypt → decrypt"]
```
```mermaid
flowchart TD
  Q{"되돌려야 하나?"} -->|"예"| E["encrypt + 키 관리"]
  Q -->|"아니오"| N{"같은 사람을 이어 봐야 하나?"}
  N -->|"예"| H["hash + 일관된 salt"]
  N -->|"아니오"| R["replace 또는 redact"]
```

## 예시
- 상담 로그를 외주 라벨러에게 보내기 전에 이름은 `<PERSON>`으로 replace, 전화번호는 mask, 이메일은 일관 솔트 hash로 처리한다.
- 교육 활용: 같은 문장에 연산자 6종을 적용한 결과 표를 만들어 "무엇을 잃고 무엇을 남기나"를 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 익명화(되돌릴 수 없음) | replace·redact·mask·솔트 hash |
| 가명화(되돌릴 수 있음) | encrypt + decrypt |
| [라벨링 전 마스킹](#mask-before-labeling) | 이 연산자를 쓰는 전체 절차 |

## 더 읽을거리
- [Presidio Anonymizer 문서](https://presidio.dataprivacystack.org/anonymizer/) — 연산자 표와 매개변수.
