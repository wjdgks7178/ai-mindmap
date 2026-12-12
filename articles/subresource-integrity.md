# SRI (하위 리소스 무결성)

> SRI(Subresource Integrity)는 **`<script>`·`<link>`에 파일의 해시값을 적어 두고, 브라우저가 내려받은 파일이 그 해시와 같을 때만 실행·적용하게 하는 보안 기능**이다. CDN이 변조돼도 악성 코드가 실행되지 않는다.

## 쉽게 말하면
택배를 받을 때 **봉인 스티커 번호**를 주문서와 대조하는 것이다. 번호가 다르면 열어 보지도 않고 반송한다. 배송 중(CDN) 누가 상자를 바꿔치기해도 걸러진다.

## 자세히
(MDN "Subresource Integrity" 직접 읽음, 2026-12-12.)
- **`integrity` 속성**: 공백으로 구분한 `알고리즘-base64해시` 목록. 알고리즘은 **sha256·sha384·sha512**만.
- **검증 순서**: ① 목록에서 **가장 강한 알고리즘**의 해시만 사용(약한 것은 무시) ② 내려받은 내용을 그 알고리즘으로 해시 ③ 목록 값 중 하나와 일치하면 로드, 아니면 차단하고 네트워크 오류. 실행·적용 **전에** 검사한다.
- **`crossorigin` 필수**: 교차 출처 SRI는 CORS가 필요하다. CDN이 `Access-Control-Allow-Origin` 헤더를 주고 요소에 `crossorigin="anonymous"`를 달아야 한다. `no-cors` 요청에 `integrity`가 있으면 항상 실패한다(내용 탐색 공격 방지).
- **해시 생성**: `openssl dgst -sha384 -binary FILE.js | openssl base64 -A` 후 `sha384-` 접두. 또는 srihash.org.
- **지원 요소**: `<script>`, `<link rel="stylesheet|preload|modulepreload">`.
- **한계**: 정확히 일치해야 하므로 **정상 업데이트도 해시를 갱신하기 전엔 실패**한다. 여러 해시를 적어 대체 버전을 허용할 수 있다.
- **정책 헤더**: `Integrity-Policy`는 `integrity` 없는 스크립트·스타일 요청을 차단하고, `Integrity-Policy-Report-Only`는 보고만 한다. 먼저 report-only로 배포해 위반이 없음을 확인한 뒤 강제로 전환하는 것이 일반적이다.
- AI 서비스 맥락: 챗 UI가 외부 CDN 스크립트를 불러올 때 [CSP 허용 목록 관리](#csp-allowlist-hygiene)와 함께 쓰는 방어층이다.

## 그림으로 보기
```mermaid
flowchart LR
  H["HTML: integrity=sha384-..."] --> D["브라우저가 CDN에서 파일 다운로드"]
  D --> C["다운로드 파일 해시 계산"]
  C --> M{"해시 일치?"}
  M -->|예| R["실행/적용"]
  M -->|아니오| B["차단: 네트워크 오류"]
```
```mermaid
flowchart TD
  CDN["CDN 변조"] --> X["내용 바뀜 → 해시 불일치"]
  X --> Y["악성 스크립트 실행 안 됨"]
```

## 예시
```html
<script src="https://cdn.example.com/lib.js"
        integrity="sha384-(실제 해시)" crossorigin="anonymous"></script>
```
라이브러리 버전을 올릴 때는 새 파일의 해시로 속성도 같이 교체한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SRI | 받은 파일이 기대한 내용인지 검증 |
| [CSP](#csp-allowlist-hygiene) | 어느 출처를 허용할지 제한 |
| HTTPS | 전송 구간 암호화(원본 서버가 변조되면 못 막음) |
| 코드 서명 | 배포자 신원 검증 |

## 더 읽을거리
- [Subresource Integrity — MDN](https://developer.mozilla.org/en-US/docs/Web/Security/Subresource_Integrity) — 속성·검증·한계·정책 헤더, 직접 읽음.
