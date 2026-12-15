# 동시 실행 제한

> 동시 실행 제한은 **한 번에 병렬로 보내는 API 호출 수를 클라이언트에서 제한**해 429(속도 제한) 오류를 피하고 안정적으로 처리량을 확보하는 방법이다. Anthropic API는 동시 호출 수가 아니라 분당 요청·토큰과 증가 속도(램프)로 제한하므로 이를 고려해 조절한다.

## 쉽게 말하면
고속도로 톨게이트에 차가 한꺼번에 몰리면 막힌다. 입구에서 차를 일정 간격으로 들여보내는 신호등이 동시 실행 제한이다. 처리 속도를 높이려고 모든 일을 한 번에 던지면 오히려 거절당한다.

## 자세히
Anthropic Rate limits 문서를 직접 열어 확인했다(2026-12-15). 문서에 "동시 호출 수" 자체를 직접 제한한다는 항목은 보이지 않았고, 아래 제한들이 병렬 호출 설계를 좌우한다.
- **기본 제한**: 모델별 RPM(분당 요청), ITPM(분당 입력 토큰), OTPM(분당 출력 토큰). 초과하면 어떤 제한인지 설명하는 **429**가 온다. 예: Build 티어 Sonnet 5.5는 RPM 10,000, ITPM 5,000,000, OTPM 1,000,000.
- **토큰 버킷**: 제한은 고정 간격으로 초기화되지 않고 최대치까지 **연속적으로 보충**된다. 분당 60 요청은 초당 1건으로 집행될 수 있어 **짧은 몰림도 오류**를 일으킨다.
- **램프 제한(ramp limits)**: 사용량이 **급증**하면 ITPM·OTPM 제한 아래여도 429가 올 수 있다. 램프 한도는 최근 최대 분당 사용량 + 한 단계(step)이고 모델별로 다르다. 에러의 `error.details.error_code`가 `ramp_limit_exceeded`다. 문서의 대응: `retry-after` 초만큼 기다리고, **성공하는 수준에서 유지한 뒤 분당 최대 한 단계씩 늘리고**, 예약·대량 작업은 낮게 시작해 **고르게 분산**한다. 배치 API는 램프 제한 대상이 아니다.
- **재시도**: `retry-after` 헤더가 있으면 그만큼 기다린다(모든 429에 있는 것은 아님). 월 지출 한도 429(`enforced_spend_limit_reached`)에는 `retry-after`가 없어서 재시도해도 계속 실패한다.
- **캐시 인식 ITPM**: 캐시에서 읽은 토큰(`cache_read_input_tokens`)은 ITPM에 세지 않으므로 캐시를 쓰면 같은 한도로 더 많이 처리한다. OTPM은 실제 생성된 토큰만 세며 `max_tokens`는 영향이 없다.
- **헤더 활용**: `anthropic-ratelimit-requests-remaining`, `...-input-tokens-remaining`, `...-reset` 등으로 남은 여유를 보고 동시 실행 수를 조절한다.
- **설계**(이 지도의 제안):
  1. 클라이언트에 세마포어(동시 N개)와 토큰 버킷을 둔다.
  2. 시작은 낮게(N=2~4), 429 없이 1~2분 유지되면 한 단계씩 증가.
  3. 429 수신 시 `retry-after` 준수 + 동시 수 절반으로 감소(AIMD 방식).
  4. 대량 비동기 작업은 배치 API로 이관.
  5. 워크스페이스별 한도를 따로 정해 다른 서비스를 보호한다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["작업 대기열"] --> S["세마포어: 동시 N개"]
  S --> A["API 호출"]
  A --> R{"응답"}
  R -->|"성공 1~2분 지속"| U["N 한 단계 증가"]
  R -->|"429"| W["retry-after 대기 + N 절반"]
```
```mermaid
flowchart TD
  L["429의 원인"] --> L1["RPM·ITPM·OTPM 초과"]
  L --> L2["램프 제한: 급증"]
  L --> L3["월 지출 한도(재시도 무의미)"]
```

## 예시
```python
sem = asyncio.Semaphore(4)           # 시작은 낮게
async def call(x):
    async with sem:
        return await client.messages.create(...)   # SDK가 retry-after 존중
```
- 야간 문서 요약 1만 건: 처음 10분은 동시 4개로 시작해 오류가 없으면 8, 12개로 올리고, 긴급하지 않으므로 배치 API 사용을 우선 검토한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 동시 실행 제한 | 클라이언트가 병렬 호출 수를 제한 |
| 속도 제한(RPM·TPM) | 서버가 분당 사용량을 제한 |
| 램프 제한 | 사용량 증가 속도를 제한 |
| [429 대응](#rate-limit-429) | 오류가 났을 때의 재시도 전략 |

## 더 읽을거리
- [Rate limits (Anthropic)](https://platform.claude.com/docs/en/api/rate-limits) — 한도·램프·헤더.
- [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — 캐시와 처리량.
