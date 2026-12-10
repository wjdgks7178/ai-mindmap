# Origin·Referer 검증

> 요청의 **`Origin`·`Referer` 헤더의 출처가 서버가 기대한 출처와 정확히 같은지** 확인하는 CSRF 방어. 헤더가 없거나 `Origin: null`이면 동일 출처 증거가 되지 않는다.

## 쉽게 말하면
방문자의 출입증 발급처가 우리 건물인지 확인하되, 발급처 표기가 없으면 통과시키지 않는 것이다.

## 자세히
(OWASP CSRF 방지 치트시트 직접 확인.)
- **전체 출처(origin)** 를 비교해 비슷한 모양의 도메인(lookalike)이 통과하지 못하게 한다.
- 헤더 누락이나 `Origin: null`은 동일 출처 요청의 증거가 아니므로, 다른 방어가 통과하지 않으면 **거부**한다.
- SameSite와 마찬가지로 단독이 아니라 다른 방어와 함께 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  R["요청 Origin"] --> C{"기대 출처와 정확히 일치?"}
  C -->|예| OK["허용"]
  C -->|아니오·null·없음| X["다른 방어 확인 / 거부"]
```

## 예시
`https://app.example.com`만 허용, `https://app.example.com.evil.net`은 거부.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정확 비교 | 안전 |
| 부분 문자열 비교 | 우회 위험 |

## 더 읽을거리
- [OWASP Cheat Sheet: CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) — 직접 읽음.
