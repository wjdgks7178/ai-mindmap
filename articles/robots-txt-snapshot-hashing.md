# robots.txt 스냅샷과 해시

> 데이터를 수집한 그 순간의 robots.txt 원문, SHA-256 해시, 조회 시각, HTTP 상태를 함께 보관해 두는 기록 방식. "그때 이 사이트가 수집을 허용했는가"를 나중에 증거로 보여 주기 위한 것이다.

## 쉽게 말하면
식당 출입문의 "촬영 금지" 안내문은 언제든 바뀐다. 나중에 "그날은 허용이었다"고 말하려면 그날 안내문을 사진으로 찍어 날짜와 함께 보관해야 한다. 스냅샷은 그 사진, 해시는 "사진이 바뀌지 않았다는 도장"이다.

## 자세히
(RFC 9309 "Robots Exclusion Protocol" 본문을 열어 확인했고, 해시 예는 내가 직접 계산했다.)
- **왜 필요한가(제안)**: robots.txt는 언제든 바뀌고, RFC 9309는 크롤러가 캐시를 24시간 넘게 쓰지 말라고 권고한다(2.4, 접속 불가일 때는 예외). 그러니 수집 시점마다 어떤 버전을 읽고 따랐는지 남겨야 나중에 설명할 수 있다.
- **보관할 항목(제안)**: URL, 조회 시각(UTC), HTTP 상태, 최종 URL(리다이렉트 후), 바이트 수, 원문 본문, SHA-256 해시, 사용한 크롤러 이름(User-agent), 파서·버전.
- **RFC가 정한 접근 결과(보관 상태 필드에 반영)**: 성공(2xx)이면 파싱 가능한 규칙을 따라야 한다. 리다이렉트는 최소 5번까지 따라가야 하며, 5번을 넘기면 파일이 없는 것으로 가정할 수 있다. 4xx는 "unavailable"(접근 가능), 5xx는 "unreachable"(전체 금지로 가정). 파싱 한도는 최소 500 KiB여야 한다(2.5).
- **해시 예**: 본문 `User-agent: *\nDisallow: /private/\n`(34바이트)의 SHA-256은 `efc4db54…355a`. 줄 끝에 `#` 한 글자만 더해도 해시는 완전히 달라진다(`0f2135de…`). 해시가 같으면 같은 본문이고, 다르면 바뀐 것이다.
  ```json
  {"url":"https://example.com/robots.txt","fetched_at":"2026-12-01T03:00:00Z",
   "status":200,"sha256":"efc4db54...355a","bytes":34}
  ```
- **한계**: 해시는 파일이 같다는 것만 증명하며 "허용 여부 판단이 맞았다"는 증명은 아니다. 시각 위조를 막으려면 서명·외부 타임스탬프가 필요하다(제안). robots.txt는 접근 규칙일 뿐 약관·저작권 판단을 대신하지 않는다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as 수집기
  participant S as 사이트
  participant L as 기록 저장소
  C->>S: GET /robots.txt
  S-->>C: 상태 코드와 본문
  C->>L: 시각, 상태, 본문, SHA-256 저장
  C->>C: 규칙대로 수집 여부 결정
```
```mermaid
flowchart LR
  A["오늘 해시"] --> D{"어제 해시와 같나"}
  B["어제 해시"] --> D
  D -- 다름 --> E["변경 알림, 재검토"]
  D -- 같음 --> F["기존 판단 유지"]
```

## 예시
```python
import hashlib, datetime, requests
r = requests.get("https://example.com/robots.txt", timeout=10)
rec = {"url": r.url, "status": r.status_code,
       "fetched_at": datetime.datetime.utcnow().isoformat() + "Z",
       "sha256": hashlib.sha256(r.content).hexdigest(), "bytes": len(r.content)}
```
- 학습 데이터 수집 시 도메인별로 이 기록을 남겨 두고, 문의가 오면 그날 규칙을 제시한다.
- 교육: 같은 사이트의 robots.txt를 이틀 간격으로 저장해 해시 비교로 변경을 찾게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스냅샷 | 그때의 원문을 그대로 저장 |
| 해시 | 원문이 바뀌었는지 짧게 확인 |
| [RFC 9309의 4xx·5xx 처리](#rfc9309-4xx-5xx-handling) | 상태 코드별로 허용·금지를 어떻게 가정하나 |
| [이용약관 AI 조항 검토](#tos-ai-clause-review) | robots.txt와 별개로 사람이 읽어야 하는 조항 |

## 더 읽을거리
- [RFC 9309: Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html) — 접근 결과, 캐시 24시간, 500 KiB 한도.
