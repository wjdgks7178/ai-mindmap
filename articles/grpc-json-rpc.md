# gRPC와 JSON-RPC

> 둘 다 **"원격에 있는 함수를 부르는"** RPC 방식이다. **gRPC**는 프로토콜 버퍼로 서비스를 정의하고 코드를 생성하며 스트리밍과 마감시한을 지원하고, **JSON-RPC 2.0**은 JSON으로 메서드 이름과 인자를 보내는 아주 가벼운 규격이다. MCP도 JSON-RPC 기반이다.

## 쉽게 말하면
REST가 "자원(명사)에 동사를 적용"하는 방식이라면, RPC는 "이 함수 호출해 줘"라고 직접 말하는 방식이다. gRPC는 **계약서(.proto)를 먼저 쓰고 자동으로 통역사 코드를 만드는** 엄격한 방식이고, JSON-RPC는 **쪽지에 함수 이름과 값을 적어 보내는** 간단한 방식이다.

## 자세히
(gRPC 공식 문서 "Core concepts"와 JSON-RPC 2.0 명세를 2026-12-14에 읽었다.)
- **gRPC(문서)**
  - **서비스 정의**: 기본적으로 **프로토콜 버퍼**를 인터페이스 정의 언어(IDL)로 사용해 서비스와 메시지를 정의하고, 컴파일러 플러그인이 클라이언트 스텁과 서버 코드를 **생성**한다.
  - **RPC 네 종류**: 단항(unary, 요청 1 응답 1), 서버 스트리밍, 클라이언트 스트리밍, 양방향 스트리밍(각 스트림 안의 메시지 순서는 보존).
  - **마감시한(deadline)과 타임아웃**: 클라이언트가 기다릴 시간을 정하고 넘기면 `DEADLINE_EXCEEDED`로 끝난다. **취소**는 양쪽이 언제든 할 수 있으나 취소 전 변경은 롤백되지 않는다.
  - **메타데이터**(인증 정보 같은 키-값), **상태 코드+메시지**, **채널**(호스트·포트 연결).
- **JSON-RPC 2.0(명세)**
  - **요청**: `jsonrpc: "2.0"`, `method`, 선택적 `params`(배열 또는 객체), `id`(응답과 짝짓기).
  - **응답**: `result` 또는 `error` 중 하나(둘 다 아님). `error`는 정수 `code`, 짧은 `message`, 선택적 `data`.
  - **알림(notification)**: `id`가 없는 요청, 서버는 응답하지 않는다. **배치**: 요청 배열, 응답은 순서 무관.
  - **표준 오류 코드**: -32700 구문 오류, -32600 잘못된 요청, -32601 메서드 없음, -32602 잘못된 인자, -32603 내부 오류, -32000~-32099 구현 정의.
- **언제 무엇을(해석)**
  | 상황 | 후보 |
  |---|---|
  | 마이크로서비스 간 고성능·강타입·스트리밍 | gRPC |
  | 단순한 JSON 기반 원격 호출, 도구 프로토콜 | JSON-RPC |
  | 공개 웹 API, 브라우저 친화 | REST/HTTP JSON |
- **AI 도구 프로토콜과의 연결(해석)**: MCP는 JSON-RPC 2.0 메시지를 쓰는 것으로 알려져 있다(MCP 명세는 이 노드에서 직접 확인하지 않았다). 에이전트가 도구를 "함수 호출"로 다루는 사고방식이 RPC와 닿는다.
- **주의(문서)**: gRPC에서 클라이언트와 서버가 호출의 성공 여부에 대해 서로 다른 결론에 이를 수 있다(상태가 각자 결정됨).

## 그림으로 보기
```mermaid
flowchart TD
  P[".proto 정의"] --> G["코드 생성"]
  G --> C["클라이언트 스텁"]
  G --> S["서버 구현"]
  C -- "RPC (단항·스트리밍)" --> S
```
```mermaid
sequenceDiagram
  participant C as 클라이언트
  participant S as 서버
  C->>S: {"jsonrpc":"2.0","method":"sum","params":[1,2],"id":1}
  S-->>C: {"jsonrpc":"2.0","result":3,"id":1}
```

## 예시
```json
{"jsonrpc":"2.0","method":"subtract","params":{"minuend":42,"subtrahend":23},"id":3}
```
- 교육 소재: 같은 기능을 REST(`POST /orders/1/cancel`), gRPC(`CancelOrder`), JSON-RPC(`method: "cancelOrder"`)로 쓰는 세 가지 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| REST | 자원 중심. HTTP 동사·상태 코드 활용 |
| RPC | 동작(함수) 중심 호출 |
| gRPC | protobuf·코드 생성·스트리밍·마감시한 |
| JSON-RPC | JSON 메시지 규격. 전송 방식과 무관 |

## 더 읽을거리
- [Core concepts (gRPC)](https://grpc.io/docs/what-is-grpc/core-concepts/) — 서비스 정의, RPC 종류, 마감시한(직접 읽음).
- [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification) — 요청·응답·오류 코드(직접 읽음).
