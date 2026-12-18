# MCP 헤더 미러링

> Streamable HTTP 전송은 JSON-RPC 본문의 일부 필드를 **HTTP 헤더로 복사(미러링)**한다. 필수 표준 헤더는 `Mcp-Method`(메서드)와 `Mcp-Name`(도구·리소스 이름)이며, 덕분에 **게이트웨이·로드밸런서가 본문을 파싱하지 않고도** 요청을 라우팅·검사할 수 있다. 본문이 "진실의 원천"이고, 서버는 헤더와 본문이 다르면 **400 + `-32020 HeaderMismatch`**로 거절한다.

## 쉽게 말하면
택배 상자 겉면에 "받는 사람·내용물 종류"를 적어 두면 물류센터가 상자를 열지 않고도 분류할 수 있다. 상자 안 송장(본문)과 겉면이 다르면 사고가 나므로 검수대에서 둘이 일치하는지 확인하고 다르면 반송한다.

## 자세히
(MCP 사양 draft의 "Streamable HTTP" 페이지 Request Metadata 절을 2026-12-18에 직접 읽음. 초안 문서)
- **필수 표준 헤더(이 개정의 요구)**
  | 헤더 | 출처 필드 | 필요한 요청 |
  |---|---|---|
  | `MCP-Protocol-Version` | 본문 `_meta`의 프로토콜 버전 | 모든 POST |
  | `Mcp-Method` | `method` | 모든 요청 |
  | `Mcp-Name` | `params.name` 또는 `params.uri` | `tools/call`, `resources/read`, `prompts/get` |
- **예**: `tools/call`의 `get_weather` → `Mcp-Method: tools/call`, `Mcp-Name: get_weather`.
- **커스텀 헤더**: 서버가 도구 `inputSchema`의 매개변수에 **`x-mcp-header`** 확장 속성을 달면(예: `"x-mcp-header": "Region"`) 클라이언트는 그 값을 `Mcp-Param-Region: us-west1` 헤더로 미러링해야 한다(클라이언트 MUST 지원, 서버는 선택). 제약: 비어 있으면 안 되고 HTTP 필드명 토큰 규칙을 따라야 하며, 정수·문자열·불리언만 가능(`number` 불가), 스키마 루트에서 `properties`만 거쳐 닿는 곳에만 허용. 위반 도구는 클라이언트가 `tools/list` 결과에서 **제외**한다.
- **값 인코딩**: 비ASCII·제어 문자·앞뒤 공백이 있으면 `=?base64?<Base64(UTF-8)>?=` 형식으로 인코딩. 센티널 패턴과 같은 평문 값도 인코딩해 모호성을 없앤다. 서버는 비교 전에 디코딩.
- **서버 검증**: 헤더와 본문 값이 다르거나 필수 헤더가 없거나 문자가 부적절하면 `400 Bad Request` + JSON-RPC 오류 코드 **`-32020` (`HeaderMismatch`)**. 왜: 로드밸런서는 헤더로 라우팅하고 서버는 본문으로 실행할 때 서로 다른 "진실"을 보는 **보안 허점**을 막기 위해서다. 정수는 문자열이 아니라 숫자로 비교(`42.0`과 `42`는 같음).
- **중간 장치**: 헤더로 정책(예: 테넌트별 속도 제한)을 시행하는 중개자는 `MCP-Protocol-Version`이 헤더-본문 검증을 요구하는 버전인지 확인하고, 구버전이거나 헤더가 없으면 **신뢰하지 말고 거절**하는 편이 좋다(SHOULD). 클라이언트가 `HeaderMismatch`를 받으면 `tools/list`로 스키마 변경을 확인한 뒤 재시도.

## 그림으로 보기
```mermaid
flowchart LR
    B["JSON-RPC 본문<br/>method, params.name"] -->|"미러링"| H["HTTP 헤더<br/>Mcp-Method, Mcp-Name"]
    H --> G["게이트웨이: 본문 파싱 없이 라우팅·제한"]
    H --> S["서버: 헤더와 본문 일치 검증"]
    S -->|"불일치"| E["400 + -32020 HeaderMismatch"]
```
```mermaid
sequenceDiagram
    participant C as 클라이언트
    participant G as 게이트웨이
    participant S as 서버
    C->>G: POST (Mcp-Method: tools/call, Mcp-Name: get_weather)
    G->>S: 헤더로 라우팅
    S->>S: 본문과 대조
    S-->>C: 200 응답
```

## 예시
```http
POST /mcp HTTP/1.1
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: execute_sql
Mcp-Param-Region: us-west1
```
- 게이트웨이가 `Mcp-Name`으로 위험 도구(`delete_*`)에 대한 호출만 별도 속도 제한.
- 교육 포인트: "겉면 라벨과 내용물이 달라도 되나?" — 두 곳이 서로 다른 정보를 믿으면 보안 문제가 생긴다는 설계 원칙.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 헤더 미러링 | 본문 필드를 헤더에 복사해 중개 장치가 읽게 함 |
| 본문(`_meta`) | 프로토콜 정보의 진실의 원천 |
| [MCP 전송](#mcp-transport) | stdio·Streamable HTTP 운반 방식. 헤더는 HTTP 전용 |
| [Origin 검증](#mcp-origin-validation) | 요청 출처를 확인하는 별개의 보안 장치 |

## 더 읽을거리
- [MCP 사양: Streamable HTTP (draft)](https://modelcontextprotocol.io/specification/draft/basic/transports/streamable-http.md) — 표준 헤더, `x-mcp-header`, 값 인코딩, HeaderMismatch(-32020)를 확인.
