# 속도 제한(429)과 재시도

> 서버가 "요청이 너무 많으니 천천히"라고 알리는 응답이 **429 Too Many Requests**. `Retry-After` 헤더가 있으면 그만큼 기다렸다가, 없으면 지수 백오프로 재시도한다.

## 쉽게 말하면
은행 창구에서 "번호표 뽑고 잠시 기다려 주세요"라고 하는 것과 같다. 계속 창구를 두드리면 더 오래 기다리게 된다.

## 자세히
MDN 429 문서를 확인했다.
- 429는 **일정 시간 안에 요청이 너무 많음**을 뜻하며 이를 속도 제한(rate limiting)이라 한다. 서버 전체·리소스별로 걸릴 수 있고 보통 IP에, 인증된 요청이면 사용자·앱 단위에 걸린다.
- `Retry-After` 헤더: 재시도까지 기다릴 시간. 초 단위(예: 3600 = 60분) 또는 HTTP 날짜 형식.
- **클라이언트 대응**: ① 즉시 중단(무한 루프 수정) ② `Retry-After`를 지켜 기다림 ③ 헤더가 없으면 **지수 백오프+지터**(일반 관행) ④ 재시도 횟수 상한 ⑤ 요청량 줄이기(캐시·배치·폴링 간격 늘리기).
- 예시 코드의 핵심: 429면 `Retry-After`(초 또는 날짜) 값을 읽어 대기, 없으면 `min(2^시도×1000ms, 60000ms)+무작위 최대 1초`.
- AI API에서: 모델 호출도 분당 요청·토큰 한도에 걸린다. 한도 사전 점검에 [토큰 세기](#count-tokens-before-call)가 도움이 된다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as 클라이언트
  participant S as 서버
  C->>S: 요청
  S-->>C: 429 + Retry-After: 30
  C->>C: 30초 대기
  C->>S: 재요청
  S-->>C: 200 OK
```
```mermaid
flowchart TD
  E["429 수신"] --> H{"Retry-After 있음?"}
  H -->|"예"| W["그 시간 대기"]
  H -->|"아니오"| B["지수 백오프+지터"]
  W --> M{"재시도 상한 초과?"}
  B --> M
  M -->|"예"| F["오류 보고"]
  M -->|"아니오"| R["재시도"]
```

## 예시
```javascript
if (res.status === 429) {
  const ra = res.headers.get("Retry-After");
  await sleep(ra ? Number(ra)*1000 : backoff(attempt));
}
```
- 병렬로 문서 1000건을 요약할 때 동시 실행 수를 5~10으로 제한하고 429가 오면 자동 감속.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 429 | 요청 빈도 초과 |
| 503 | 서버 과부하·점검 |
| 401/403 | 인증·권한 문제 |
| [HTTP 기초](#http-basics) | 상태 코드 전반 |

## 더 읽을거리
- [429 Too Many Requests (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429) — 정의와 Retry-After.
