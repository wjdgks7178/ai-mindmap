# curl로 API 호출해 보기

> `curl`은 터미널에서 **HTTP 요청을 직접 보내 보는** 도구다. API가 어떻게 동작하는지 앱 없이 확인하고, 오류의 원인을 가르는 데 쓴다.

## 쉽게 말하면
전화 걸어서 "여보세요?" 하고 상대가 응답하는지 먼저 확인하는 것과 같다. 앱이 안 될 때 curl이 되면 문제는 앱 쪽이고, curl도 안 되면 서버·키 쪽이다.

## 자세히
curl 공식 매뉴얼에서 확인한 옵션과 일반 관행을 정리한다.
- **GET**: `curl https://www.example.com/`
- **데이터 전송 `-d`**: 폼 데이터를 POST로 보냄(URL 인코딩 필요). 예: `curl -d "name=Rafael%20Sagula&phone=3320780" URL`
- **헤더 `-H`**: `curl -H "X-you-and-me: yes" 호스트`
- **응답 저장 `-o`**: 파일로 저장. **리다이렉트 따라가기 `-L`**.
- **`-i`**: 응답 헤더 포함 출력, **`-I`**: 헤더만, **`-v`**: 송수신 상세(데이터 본문은 안 보여 줌).
- (공식 매뉴얼 페이지에는 없는 일반 관행) JSON 본문: `-H "Content-Type: application/json" -d '{"a":1}'`, 메서드 지정 `-X PUT`, 실패 시 종료 코드 `--fail`.
- **키 다루기**: API 키는 명령에 직접 쓰지 말고 환경 변수(`$API_KEY`)로. 셸 기록·화면 공유에 노출되기 때문이다([비밀값 환경 변수](#env-secrets) 참고).
- 읽는 법: 상태 코드(200 성공, 401 인증, 403 권한, 429 [속도 제한](#rate-limit-429), 5xx 서버 오류)부터 본다.

## 그림으로 보기
```mermaid
flowchart LR
  T["터미널: curl"] --> R["요청: 메서드·헤더·본문"]
  R --> S["서버/API"]
  S --> P["응답: 상태 코드·헤더·본문"]
  P --> T
```
```mermaid
flowchart TD
  F["앱에서 API 오류"] --> C{"curl로 재현?"}
  C -->|"됨"| A["앱 코드 문제"]
  C -->|"안 됨"| B["키·URL·서버 문제"]
```

## 예시
```bash
curl -i https://api.example.com/health
curl -s -H "Authorization: Bearer $API_KEY" \
     -H "Content-Type: application/json" \
     -d '{"model":"...","messages":[{"role":"user","content":"hi"}]}' \
     https://api.example.com/v1/messages
```
- 응답이 401이면 키, 404면 URL, 429면 호출 빈도를 의심한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| curl | 명령줄 요청 도구 |
| Postman 등 | GUI 도구 |
| SDK | 코드 라이브러리 |
| [HTTP 메서드](#http-methods) | curl이 보내는 동사 |

## 더 읽을거리
- [curl 매뉴얼](https://curl.se/docs/manual.html) — 기본 사용 예.
