# 도구 오류 메시지 설계

> 도구가 실패했을 때 "무엇이 왜 틀렸고 다음에 무엇을 하면 되는지"를 구체적으로 알려 주어, 에이전트가 스스로 고쳐 재시도하게 만드는 오류 응답 설계.

## 쉽게 말하면
내비게이션이 "오류 0x5F"라고만 하면 운전자는 멈춘다. "이 길은 공사 중이니 다음 교차로에서 우회하세요"라고 하면 계속 간다. 에이전트에게 오류 메시지는 다음 행동의 유일한 단서다.

## 자세히
(출처: Anthropic Engineering "Writing tools for agents", MCP 도구 명세를 열어 확인, 2026-12-04. 글의 예시 문구는 이미지라 직접 인용하지 않음.)
- **원칙**: 입력 검증 실패 등에서 불투명한 오류 코드나 스택 트레이스 대신, 구체적이고 실행 가능한 수정 방법을 적는다(글의 권고).
- **MCP의 두 오류 경로**: 프로토콜 오류(JSON-RPC, 예: 알 수 없는 도구·잘못된 인자)와 도구 실행 오류(결과에 `isError: true` + 텍스트). 모델이 읽고 고칠 수 있는 업무·입력 오류는 후자에 담는 것이 일반적이다.
- **좋은 오류의 요소**: ① 어떤 인자가 ② 어떤 값이어서 ③ 왜 거부됐고 ④ 허용 형식 예시·가까운 대안 ⑤ 다음에 부를 도구(예: "먼저 customers_search로 ID를 구하세요").
- **피할 것**: 스택 트레이스 전체, 내부 경로·비밀값, "Error 400" 한 줄.
- **개선 루프**: 평가 기록에서 같은 오류가 반복되면 설명이나 오류 문구가 부족한 신호다.

## 그림으로 보기
```mermaid
flowchart TD
  C["도구 호출"] --> V{"검증"}
  V -->|"통과"| OK["결과 반환"]
  V -->|"실패"| E["구체적 오류<br/>원인+예시+다음 행동"]
  E --> R["에이전트 수정 후 재호출"]
  R --> C
```
```mermaid
flowchart LR
  B["Error 400"] -->|"단서 없음"| X["추측 재시도 반복"]
  G["date는 YYYY-MM-DD, 받은 값 12/4"] -->|"단서 충분"| Y["1회 수정으로 성공"]
```

## 예시
나쁜 예: `{"isError":true,"content":[{"type":"text","text":"Invalid input"}]}`
좋은 예:
```json
{"isError":true,"content":[{"type":"text",
 "text":"start_date 형식 오류: '12/4'. YYYY-MM-DD로 보내세요(예: 2026-12-04). 기간은 최대 90일."}]}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 도구 오류 메시지 | 실패 후 복구 안내 |
| [실수 방지형 도구 설계](#poka-yoke-tools) | 애초에 틀리기 어렵게 인자 구조 설계 |
| [도구 응답 토큰 상한](#tool-response-token-cap) | 성공 응답의 크기 제어 |
| [도구 설명 작성법](#tool-description-design) | 호출 전 안내 |

## 더 읽을거리
- [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) — 오류 응답은 "구체적이고 실행 가능하게"(열어서 확인).
- [MCP Tools 명세 — Error Handling](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) — 프로토콜 오류와 isError(열어서 확인).
