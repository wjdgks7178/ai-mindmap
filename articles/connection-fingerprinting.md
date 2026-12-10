# 연결 지문

> **TLS·HTTP/2 연결 특성과 헤더 순서**로 클라이언트를 식별해, 주장하는 기기와 실제 접속 방식이 다른 요청을 의심하는 기법(예: JA3).

## 쉽게 말하면
손님이 "나는 모바일 사용자"라고 말하지만 걸음걸이와 신발 자국이 자동화 기계인 경우를 알아채는 것이다.

## 자세히
(OWASP 방어 치트시트 직접 확인.)
- 기법: JA3, HTTP/2 지문, HTTP 헤더 순서. 문서는 JA3 외 TLS 세부는 다루지 않는다.
- **교차 확인**: 연결 지문을 주장된 기기와 비교한다. 모바일 브라우저라고 하는데 스크립트 클라이언트의 연결 프로파일이면 의심.
- 기기 지문(device fingerprinting)과 구분: 기기 지문은 OS·브라우저·언어와 JS로 얻는 화면·글꼴 등(예: fingerprintjs2)이며 클라이언트가 보낸 값이라 **위조 가능**해서 단독 신호로 쓰지 않는다.

## 그림으로 보기
```mermaid
flowchart TD
  R["요청"] --> C["연결 지문 JA3 등"]
  R --> D["주장된 기기 정보"]
  C --> X{"불일치?"}
  D --> X
  X -->|예| S["의심 점수 ↑"]
```

## 예시
User-Agent는 iPhone Safari인데 TLS 지문이 파이썬 요청 라이브러리와 같다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 연결 지문 | 전송 계층 특성 |
| 기기 지문 | 클라이언트 보고 값(위조 가능) |

## 더 읽을거리
- [OWASP Cheat Sheet: Credential Stuffing Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.html) — 직접 읽음.
