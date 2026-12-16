# MCP modelPreferences

> MCP 서버가 클라이언트에게 LLM 호출을 부탁할 때, **특정 모델 이름 대신 "비용·속도·지능 중 무엇이 중요한가"를 0~1 숫자와 힌트로 알려 주는** 선호 설정.

## 쉽게 말하면
식당에서 "스테이크 A5 등급"을 콕 집어 주문하는 대신 "가격은 별로 안 중요, 빨리 나오는 게 중요, 맛은 중간"이라고 말하면 주방이 알아서 고르는 방식이다. 서버는 모델을 모르고, 클라이언트가 가진 모델 중 고른다.

## 자세히
(MCP 사양 Sampling, 2026-12-16 확인.)
- 세 가지 우선순위(0~1): `costPriority`(높을수록 저렴한 모델 선호), `speedPriority`(낮은 지연), `intelligencePriority`(고급 능력).
- `hints`: 모델 이름 **부분 문자열** 배열(예: `claude-3-sonnet`, 그다음 `claude`). 앞에서부터 우선, 클라이언트가 다른 제공자의 비슷한 모델로 **대응시켜도 된다**(예: Gemini만 있으면 gemini-1.5-pro). 힌트는 **조언**일 뿐이고 최종 선택은 클라이언트가 한다.
- 이유: 서버는 클라이언트가 어떤 모델에 접근할 수 있는지 모르기 때문에 이름 고정 요청이 불가능하다.
- **중요(2026-12-16 확인)**: 사양은 Sampling 기능을 프로토콜 버전 `2026-07-28`부터 **deprecated**로 표시한다. 최소 12개월은 사양에 남지만, 새 구현은 채택하지 말고 LLM 제공자 API를 직접 쓰라고 권고한다.

## 그림으로 보기
```mermaid
flowchart LR
  S["MCP 서버"] -->|"cost 0.3 / speed 0.8 / intelligence 0.5<br/>hints: claude-3-sonnet"| C["클라이언트"]
  C --> M{"보유 모델 중 선택"}
  M --> R["선택한 모델로 생성"]
  R --> S
```

## 예시
```json
"modelPreferences": {
  "hints": [{"name": "claude-3-sonnet"}, {"name": "claude"}],
  "costPriority": 0.3, "speedPriority": 0.8, "intelligencePriority": 0.5
}
```
- 분류 같은 단순 요청: cost·speed 높게. 복잡한 요약: intelligence 높게.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| modelPreferences | 모델 선택을 위한 선호(조언) |
| `systemPrompt`·`temperature` | 클라이언트가 수정·무시 가능 |
| `maxTokens` | 클라이언트가 반드시 지켜야 함 |

## 더 읽을거리
- [MCP Sampling 사양](https://modelcontextprotocol.io/specification/latest/client/sampling) — 선호 시스템과 deprecation 공지.
