# 모델별 사용량 집계

> 에이전트 한 번 실행에서 메인 루프·서브에이전트·여러 모델이 쓴 토큰과 비용을 빠짐없이, 중복 없이 합산하는 방법. Claude Agent SDK에서는 결과 메시지의 `modelUsage`(Python은 `model_usage`)가 기준이다.

## 쉽게 말하면
회사 법인카드 정산이다. 본사 직원(메인 에이전트)뿐 아니라 파견 직원(서브에이전트)과 부서별 카드(모델별)까지 모아야 총액이 맞는다. 영수증 사본이 여러 장이면 같은 건을 두 번 세지 않게 영수증 번호로 걸러야 한다.

## 자세히
(출처: Claude Agent SDK "Track cost and usage" 문서를 열어 확인, 2026-12-04. 필드·버전 요건은 바뀔 수 있다.)
- **비용은 추정치**: `total_cost_usd`·`costUSD`는 SDK가 번들된 가격표로 로컬 계산한 **클라이언트 추정**이다. 가격 변경·미인식 모델·모델링 못 한 청구 규칙 때문에 실제 청구와 다를 수 있으니 사용자에게 청구하거나 재무 결정을 내리는 데 쓰지 않는다. 정확한 청구는 조직 비용 관리 화면에서 본다.
- **범위 용어**: `query()` 한 번 = 여러 단계(step). 세션 = `resume`으로 이어진 `query()` 모음. 이어받은 호출의 결과는 세션 전체 지출을 포함하므로 합산하면 이중 계산이다.
- **서브에이전트 포함 여부**: `usage`는 **제외**(메인 루프만), `total_cost_usd`와 `modelUsage`는 **포함**. 그래서 문서는 전체 트리 집계에 `modelUsage`를 권한다.
- **모델별 분해**: `modelUsage`는 모델명 → 토큰·비용 맵. Haiku는 서브에이전트, Opus는 메인처럼 모델을 섞을 때 어디서 쓰이는지 본다. `costBasis`(list·managed·unknown)가 어떤 가격표로 계산했는지 알려 준다(Claude Code v2.1.246 이상).
- **중복 계산 방지**: 병렬 도구 호출 때 같은 응답에서 나온 어시스턴트 메시지들이 같은 ID와 같은 usage를 공유한다 → ID로 중복 제거. 단계별 `output_tokens`는 자리표시값이므로 출력 토큰은 결과 메시지에서 읽는다.
- **실패해도 비용은 든다**: 성공·오류 결과 모두 `total_cost_usd`를 담는다. `error_max_budget_usd`에서는 `usage`가 한도를 넘긴 응답을 빼므로 `total_cost_usd`·`modelUsage`로 집계. 세션이 죽으면 값이 0으로 나올 수 있어 직전 결과로 복구.
- **캐시 토큰 분리**: `cache_creation_input_tokens`(비싼 쓰기)와 `cache_read_input_tokens`(싼 읽기)를 입력 토큰과 따로 본다.

## 그림으로 보기
```mermaid
flowchart TD
  M["메인 에이전트 루프"] --> R["결과 메시지"]
  S["서브에이전트"] --> R
  R --> U["usage: 메인만"]
  R --> T["total_cost_usd: 전체 합"]
  R --> MU["modelUsage: 모델별 전체"]
```
```mermaid
flowchart LR
  A["같은 응답의 메시지 여러 개"] --> D{"message id 이미 봤나?"}
  D -->|"예"| X["건너뜀"]
  D -->|"아니오"| C["입력 토큰 합산"]
```

## 예시
```python
async for m in query(prompt="프로젝트 요약", options=opts):
    if isinstance(m, ResultMessage):
        for model, u in (m.model_usage or {}).items():
            print(model, u["costUSD"], u["outputTokens"])
```
월말 정산용 수치는 이 추정치가 아니라 조직 청구 데이터로 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| model_usage | 서브에이전트 포함, 모델별 |
| usage | 메인 루프만, 서브에이전트 제외 |
| [예산 한도](#budget-limits) | 집계한 비용으로 거는 상한 |
| [사용자별 쿼터](#per-user-quota) | 사용자·기간 단위 층층이 한도 |

## 더 읽을거리
- [Track cost and usage (Claude Agent SDK)](https://code.claude.com/docs/en/agent-sdk/cost-tracking) — modelUsage·추정치·중복 제거·캐시 토큰(열어서 확인).
