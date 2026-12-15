# curl 디버그 옵션

> curl의 디버그 옵션(`-v`, `-i`, `-I`, `--trace-ascii`)은 **요청과 응답을 눈으로 확인**하게 해 주는 스위치다. API 호출이 왜 실패하는지(헤더, 상태 코드, 인증) 볼 때 가장 먼저 쓴다.

## 쉽게 말하면
우체국에서 편지를 보낼 때 "접수증(보낸 내용)"과 "배달 결과(받은 내용)"를 같이 보여 달라고 하는 것과 같다. 문제가 생기면 보낸 편지와 돌아온 답을 비교하면 어디서 틀어졌는지 보인다.

## 자세히
curl 공식 「HTTP scripting」 문서(curl.se/docs/httpscripting.html)를 직접 열어 확인했다. `-v`의 `>`·`<`·`*` 접두 의미와 `--write-out`은 이 페이지에서 설명하지 않아 확인하지 못했다.
- **`-v` / `--verbose`**: curl이 서버로 보내는 요청과 그 밖의 부가 정보를 보여 준다. 문서는 **디버깅에 가장 유용한 옵션**이라고 부른다.
- **`-i` / `--include`**: 응답 **헤더를 본문과 함께** 출력한다. 헤더는 기본적으로 숨겨진다.
- **`-I` / `--head`**: **HEAD 요청**을 보내 헤더만 받고 본문은 받지 않는다.
- **`--trace-ascii 파일`**: curl이 보내고 받는 **모든 것**을 `--verbose`보다 더 완전하게 파일에 기록한다. 예: `curl --trace-ascii debugdump.txt https://www.example.com/`. `--trace-time`(시각 추가), `--trace-ids`(병렬 실행에서 전송·연결 구분)와 함께 쓸 수 있다.
- **함께 알아 둘 옵션**(curl 매뉴얼에서 확인한 것): `-s`는 진행 표시를 끈다. `-f/--fail`은 HTTP 400 이상이면 종료 코드 22로 끝내고 본문을 출력하지 않는다. `-H`는 헤더 추가.
- **API 디버그 요령**(이 지도의 정리):
  1. 실패하면 먼저 `-i`로 상태 코드와 응답 헤더를 본다(예: 401 인증, 429 속도 제한의 `retry-after`).
  2. 보낸 헤더와 본문이 의도와 같은지 `-v`로 확인(예: `Content-Type: application/json`이 빠졌는지, [JSON POST](#curl-json-post)).
  3. 더 자세히 필요하면 `--trace-ascii`로 파일에 남겨 비교한다.
  4. **주의**: `-v`와 trace 출력에는 **Authorization 헤더 값(API 키)이 그대로 찍힐 수 있다.** 화면 공유·로그 첨부 전에 가린다.
- 한계: 이 옵션들은 curl이 보낸 것과 받은 것만 보여 주며 서버 내부 사정은 알려 주지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  C["curl 요청"] --> S["서버"]
  S --> R["응답"]
  V["-v: 요청·부가 정보"] -.-> C
  I["-i: 응답 헤더+본문"] -.-> R
  T["--trace-ascii: 전부 파일 기록"] -.-> C
  T -.-> R
```
```mermaid
flowchart TD
  F["호출 실패"] --> A["-i로 상태 코드·헤더"]
  A --> B["-v로 보낸 요청 확인"]
  B --> D["--trace-ascii로 상세 기록"]
```

## 예시
```sh
curl -i https://api.example.com/health             # 응답 헤더까지 보기
curl -v --json '{"a":1}' https://api.example.com/  # 보낸 헤더·본문 확인
curl --trace-ascii dump.txt https://api.example.com/
```
- 키가 든 `-v` 출력을 이슈나 채팅에 붙이기 전에 `Authorization:` 줄을 지운다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `-v` | 요청과 부가 정보를 보임 |
| `-i` | 응답 헤더를 본문과 함께 보임 |
| `-I` | HEAD 요청(본문 없이 헤더만) |
| `--trace-ascii` | 송수신 전체를 파일에 더 상세히 기록 |

## 더 읽을거리
- [HTTP scripting with curl](https://curl.se/docs/httpscripting.html) — -v, -i, -I, --trace-ascii.
- [curl man page](https://curl.se/docs/manpage.html) — 전체 옵션.
- [Everything curl — POST JSON](https://everything.curl.dev/http/post/json.html) — JSON POST.
