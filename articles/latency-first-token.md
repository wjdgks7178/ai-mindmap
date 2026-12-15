# 첫 토큰 지연

> 첫 토큰 지연(time to first token)은 요청을 보낸 뒤 **응답의 첫 글자가 나올 때까지 걸리는 시간**이다. thinking이 켜진 모델에서는 선행 추론이 이 시간에 직접 영향을 주므로 effort·표시 모드·`between_tools`로 조절한다.

## 쉽게 말하면
식당에서 주문 후 첫 음식이 나오기까지의 시간이다. 주방장이 먼저 레시피를 길게 구상하면(thinking) 첫 접시가 늦게 나온다. 구상 과정을 손님에게 보고하지 않아도 되면(omitted) 바로 요리를 내기 시작할 수 있다.

## 자세히
Anthropic 문서(Thinking, Effort, Steering thinking)를 열어 확인한 내용이다(2026-12-15).
- **원인**: 적응형 thinking에서는 모델이 응답 전에 생각을 쓸 수 있다. 생각 토큰도 출력 토큰으로 생성되므로 생각이 길수록 텍스트 시작이 늦다.
- **지연을 줄이는 수단(문서 근거)**:
  1. **effort 낮추기**: "thinking이 켜진 작업에서 비용이나 지연을 낮추려면 먼저 effort를 낮춘다. 생각을 포함한 전체 응답을 줄인다." `low`는 단순 작업에서 thinking을 건너뛴다.
  2. **display `omitted`**: 사용자에게 thinking을 보여 주지 않을 때. 서버가 thinking 토큰 스트리밍을 건너뛰고 서명만 전달해 **첫 텍스트 토큰이 더 빨리** 나온다. 단 청구는 줄지 않는다.
  3. **Sonnet 5.5의 `between_tools`**: 선행 thinking을 끄는 가장 낮은 설정(`high` 이하 effort). 도구 호출 사이의 진행 업데이트는 유지된다.
  4. **프롬프트 유도**: "의심스러우면 바로 답하라" 같은 문구. 하지만 Sonnet 5.5, Haiku 5.5, Fable 5.2에서는 안정적이지 않다고 문서가 밝힌다.
- **트레이드오프**: 생각을 줄이면 지연은 줄지만 복잡한 문제의 품질이 떨어질 수 있다. 대표 트래픽으로 "첫 토큰 시간, 총 시간, 품질"을 같이 잰다.
- **측정법**(일반): 스트리밍 요청에서 요청 시각과 첫 `text_delta` 도착 시각의 차이를 기록하고 p50·p95를 본다.
- **`updates` 모드 주의**: 진행 업데이트 블록이 열리기 전 몇 초의 멈춤은 정상이라고 문서가 설명한다.
- 한계: 지연은 네트워크, 입력 길이, 서버 부하에도 좌우된다. 이 글의 수단은 thinking 관련 부분에 한정된다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as 클라이언트
  participant M as 모델
  C->>M: 요청(스트리밍)
  M->>M: 선행 thinking
  M-->>C: 첫 텍스트 토큰
  Note over C,M: 지연 = 요청 → 첫 텍스트 토큰
```
```mermaid
flowchart TD
  L["첫 토큰 지연 줄이기"] --> E["effort 낮춤"]
  L --> O["display omitted"]
  L --> B["between_tools(Sonnet 5.5)"]
  L --> P["프롬프트 유도(보조)"]
```

## 예시
- 사용자에게 추론을 보여 주지 않는 챗 UI: `thinking={"type":"adaptive","display":"omitted"}` + `effort: "low"` 조합으로 첫 글자 표시 시간을 측정해 비교한다.
- 고객 응대: 단순 FAQ는 low, 복잡 문의는 medium 이상으로 분기해 p95 첫 토큰 시간을 관리한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 첫 토큰 지연 | 첫 글자까지의 시간 |
| 총 응답 시간 | 마지막 토큰까지의 시간 |
| [생각 표시 모드](#thinking-display-modes) | omitted가 첫 토큰을 빠르게 하는 수단 |
| 비용 | 표시 모드로는 줄지 않음, effort로 줄어듦 |

## 더 읽을거리
- [Thinking (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/thinking) — omitted와 지연.
- [Steering thinking](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — effort·프롬프트 유도.
- [Effort](https://platform.claude.com/docs/en/build-with-claude/effort) — 모델별 권고.
