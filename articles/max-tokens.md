# max_tokens

> 모델이 **한 번에 생성할 수 있는 최대 토큰 수**를 정하는 설정. 이 한도에 닿으면 문장 중간이라도 생성이 멈춘다.

## 쉽게 말하면
편지지 한 장의 줄 수 제한이다. 내용이 더 남았어도 종이가 끝나면 거기서 멈춘다. 한도를 너무 작게 잡으면 답이 잘리고, 너무 크게 잡으면 비용 상한이 느슨해진다.

## 자세히
- MCP 샘플링 요청: `maxTokens`는 **필수**이고 클라이언트는 이를 **반드시 지켜야** 한다(MUST). 반면 `temperature`·`stopSequences`·`metadata`는 클라이언트가 수정·무시해도 된다(MCP 사양, 2026-12-16 확인).
- 종료 사유: 한도에 닿으면 `stopReason: "maxTokens"`. 다른 값으로 `endTurn`, `stopSequence`, `toolUse`(MCP 사양 기준 비포괄 목록).
- Claude API: `max_tokens`는 **생각(thinking)+답변 합계**의 하드 상한이다. 사고가 많으면 답이 잘릴 수 있어 `stop_reason: "max_tokens"`가 보이면 상한을 올리거나 effort를 낮춘다(Claude 문서 Steering thinking). 도구 사용 루프에서는 **요청마다** 별도의 max_tokens라 전체 턴의 총비용 상한이 아니다.
- 실무 팁: 용도별로 정한다(분류 10~50, 요약 수백, 긴 글 수천). 출력 길이는 [E2E 지연](#e2e-latency-formula)에 거의 비례한다.

## 그림으로 보기
```mermaid
flowchart LR
  G["토큰 생성"] --> C{"한도 도달?"}
  C -->|"아니오"| G
  C -->|"예"| S["중단<br/>stopReason maxTokens"]
  G --> E["자연 종료 endTurn"]
```

## 예시
```json
{"model": "...", "max_tokens": 1000, "messages": [...]}
```
- 응답 끝이 어색하게 끊기면 stop_reason을 먼저 확인한다.

## 헷갈리는 것과 비교
| 설정 | 의미 |
|---|---|
| max_tokens | 출력 토큰 상한 |
| 컨텍스트 윈도 | 입력+출력이 들어가는 전체 창 |
| [stop sequence](#stop-sequence) | 특정 문자열에서 멈춤 |

## 더 읽을거리
- [MCP Sampling 사양](https://modelcontextprotocol.io/specification/latest/client/sampling) — maxTokens·stopReason.
- [Steering thinking (Claude 문서)](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — max_tokens와 사고.
