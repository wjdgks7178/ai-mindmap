# 오류 확장 멤버

> Problem Details는 **문제 유형이 자기만의 추가 멤버**(예: 잔액, 검증 오류 목록)를 정의할 수 있고, 클라이언트는 **모르는 확장 멤버를 무시**해야 한다.

## 쉽게 말하면
공통 양식에 "추가 메모" 칸이 있어 업체마다 필요한 정보를 더 적되, 읽는 쪽은 모르는 칸은 건너뛰는 것이다.

## 자세히
(RFC 9457 직접 확인.)
- 확장 멤버 예: 잔액 수치, **검증 오류 목록** 등.
- 클라이언트는 알지 못하는 확장 멤버를 **무시**해야 한다(호환성).
- 설계 팁(일반): 확장은 해당 `type`의 문서에 정의하고, 표준 멤버 이름과 충돌하지 않게 한다.
```json
{"type":"https://example.com/probs/validation","title":"Validation failed","status":422,"errors":[{"field":"email","msg":"invalid"}]}
```

## 그림으로 보기
```mermaid
flowchart TD
  P["Problem Details"] --> S["표준 멤버"]
  P --> X["확장 멤버 (type별 정의)"]
  X --> I["모르면 무시"]
```

## 예시
필드별 검증 오류를 `errors` 확장으로 반환.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 표준 멤버 | 모든 오류 공통 |
| 확장 멤버 | 특정 type 전용 |

## 더 읽을거리
- [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) — 직접 읽음.
