# 서브에이전트 지출 상한

> `max_budget_usd`는 **서브에이전트의 요청까지 포함**해 호출 전체의 지출을 센다. 한도에 닿으면 새 서브에이전트 생성이 `Budget limit reached`로 거부되고 실행 중인 백그라운드 서브에이전트는 중단된다.

## 쉽게 말하면
프로젝트 예산에는 외주 팀(서브에이전트)이 쓰는 돈도 들어간다. 예산이 바닥나면 새 외주를 못 맡기고 진행 중인 일도 멈춘다.

## 자세히
(Agent SDK 서브에이전트·루프 문서 직접 확인.)
- 서브에이전트는 각자 API 요청을 하고 그 비용이 쿼리의 `total_cost_usd`에 포함된다. 서브에이전트가 또 서브에이전트를 만들 수 있어 하나의 프롬프트가 **에이전트 트리**로 커질 수 있다.
- 제한 3종: **깊이**(`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`, 기본 3, 1이면 서브에이전트의 추가 생성 금지), **동시성**(`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`, 기본 최소 20, 초과 시 `Concurrent subagent limit reached`), **지출**(`maxBudgetUsd`, 기본 제한 없음, 도달 시 `Budget limit reached`와 백그라운드 서브에이전트 중단). 문서 기준 TS SDK v0.3.219/Python v0.2.127 이상.
- 환경 변수는 `env` 옵션으로 주고, TS는 `env`가 하위 프로세스 환경을 **대체**하므로 `...process.env`를 펼쳐 PATH를 유지한다. Python은 병합.
- Opus 5는 서브에이전트에 더 쉽게 위임하므로 이 한도가 특히 중요하다(문서).

## 그림으로 보기
```mermaid
flowchart TD
  M["메인 에이전트"] --> S1["서브에이전트 1"]
  M --> S2["서브에이전트 2"]
  S1 --> S3["하위 서브에이전트"]
  B["max_budget_usd: 전체 합산"] -.-> M
```

## 예시
깊이 1, 동시 5, 예산 $5로 "모든 서비스 감사" 작업을 제한(문서 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 깊이 | 중첩 단계 상한 |
| 동시성 | 한꺼번에 도는 수 상한 |
| 지출 | 전체 비용 상한 |

## 더 읽을거리
- [Agent SDK: Subagents](https://code.claude.com/docs/en/agent-sdk/subagents) — 직접 읽음.
- [Agent SDK: How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop) — 직접 읽음.
