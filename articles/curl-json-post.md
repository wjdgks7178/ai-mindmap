# curl로 JSON POST

> `curl`로 JSON을 POST할 때는 `--json`(curl 7.82.0에서 추가) 한 옵션이 **본문·`Content-Type`·`Accept` 헤더 설정을 한 번에** 처리한다. 예전 방식은 `--data-binary`와 두 개의 `--header`를 직접 적었다.

## 쉽게 말하면
편지를 보낼 때 봉투에 "내용: JSON 형식, 답장도 JSON으로"라고 직접 쓰던 일을 `--json`이 대신 해 주는 것과 같다. API 키 테스트나 LLM API 호출 연습에서 가장 자주 쓰는 형태다.

## 자세히
curl 공식 문서 「Everything curl」의 POST JSON 항목을 직접 열어 확인했다.
- **`--json`**: 다음 세 옵션을 한꺼번에 대신한다 — `--data-binary [arg]`, `--header "Content-Type: application/json"`, `--header "Accept: application/json"`.
- **본문 지정 방식**:
  - 인라인: `curl --json '{"tool": "curl"}' https://example.com/`
  - 파일: `--json @json.txt`
  - 표준 입력: `echo '{"a":"b"}' | curl --json @- https://example.com/`
- **여러 번 쓰면**: 값들이 JSON 객체로 병합되지 않고 **그냥 텍스트로 이어 붙는다**(예: 파일 내용 뒤에 `, "end": "true"}`를 덧붙이는 식).
- **따옴표 문제**: JSON의 큰따옴표 때문에 셸에서 인용이 번거롭다. 문서는 JSON을 쉽게 만드는 `jo` 도구를 제안한다.
- **검증 없음**: curl은 데이터를 **그대로 보내고** 유효성을 검사하지 않는다. 응답도 파싱하지 않으므로 `jq`로 보기 좋게 출력한다.
- **옛 방식과 비교**(수동): `-H "Content-Type: application/json" -d '{"a":1}'`. `-d`/`--data`는 기본적으로 `application/x-www-form-urlencoded`로 보내므로 헤더를 지정하지 않으면 서버가 JSON으로 인식하지 못한다(curl 매뉴얼의 `-d` 설명).
- **API 호출에서**: 키 같은 인증 헤더는 `-H "x-api-key: $KEY"`처럼 환경변수로 넣고 명령 이력이나 스크립트에 하드코딩하지 않는다([gitignore로 비밀 제외](#gitignore-secrets)).
- 한계: `--json`은 curl 7.82.0 이상에서만 있다. 오래된 환경에서는 수동 방식을 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  A["--json '{...}'"] --> B["본문: --data-binary"]
  A --> C["Content-Type: application/json"]
  A --> D["Accept: application/json"]
  B --> S["서버로 POST"]
  C --> S
  D --> S
```
```mermaid
flowchart TD
  I["본문 입력 방식"] --> I1["인라인 '...'"]
  I --> I2["@파일"]
  I --> I3["@- 표준 입력"]
```

## 예시
```sh
curl https://api.example.com/v1/chat \
  -H "authorization: Bearer $API_KEY" \
  --json '{"model":"m","messages":[{"role":"user","content":"안녕"}]}'
```
- 본문이 길면 `body.json` 파일에 두고 `--json @body.json`으로 보내면 따옴표 문제를 피한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `--json` | JSON POST 한 방(헤더+본문) |
| `-d` | 기본 폼 인코딩(`application/x-www-form-urlencoded`) |
| `--data-binary` | 본문을 변형 없이 전송 |
| [curl 디버그 옵션](#http-debug-flags) | 요청·응답을 눈으로 확인하는 옵션 |

## 더 읽을거리
- [Everything curl — POST JSON](https://everything.curl.dev/http/post/json.html) — `--json` 사용법.
- [curl man page](https://curl.se/docs/manpage.html) — `-d`, `-H`, `-f` 등.
