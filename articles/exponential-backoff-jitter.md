# 지수 백오프와 지터

> **지수 백오프(exponential backoff)는 실패할 때마다 재시도 대기 시간을 곱절로 늘리는 방식이고, 지터(jitter)는 그 대기 시간에 무작위성을 섞어 여러 클라이언트의 재시도가 같은 순간에 몰리지 않게 하는 기법**이다. 둘을 함께 쓰는 것이 원격 호출 재시도의 표준이다.

## 쉽게 말하면
엘리베이터가 고장 났다가 복구됐을 때 사람들이 모두 정확히 1분 뒤, 2분 뒤, 4분 뒤에 한꺼번에 몰려들면 엘리베이터는 또 막힌다. 각자 "1분 안팎 아무 때나"로 흩어져 오면 줄이 고르게 이어진다. 그 "흩어지는 무작위"가 지터다.

## 자세히
(AWS Architecture Blog "Exponential Backoff And Jitter", Marc Brooker 직접 확인, 2026-12-10. 수치는 글의 시뮬레이션 결과이며 환경에 따라 다르다.)
- **문제 설정**: 낙관적 동시성 제어(OCC) 같은 경쟁 상황에서 N개 클라이언트가 같은 자원을 두고 겨루면, 매 라운드 한 클라이언트만 성공해 **완료 시간이 N에 선형**으로 늘고 **전체 작업량은 N²**로 늘어난다. 매 라운드 모두가 경쟁하는 것은 낭비다.
- **캡 있는 지수 백오프**: 실패할 때마다 대기 시간을 상수배하되 최댓값(cap)까지만 늘린다. 효과는 있지만 **호출이 군집(clusters)으로 몰리는 문제**는 남는다. 호출 간격은 넓어져도 같은 시점에 한꺼번에 도착해, 경쟁이 줄지 않고 아무도 경쟁하지 않는 구간만 생긴다.
- **지터 추가**: 해법은 백오프를 없애는 게 아니라 **무작위성**을 더해 몰림을 펴는 것이다. 처음 급증 이후 호출률이 거의 일정해지고, 경쟁 클라이언트 100개에서 **호출 수가 절반 넘게 줄고** 완료 시간도 크게 개선됐다.
- **세 가지 방식**: **Full Jitter**(0과 백오프 상한 사이에서 균등 무작위) / **Equal Jitter**(백오프의 절반은 유지하고 나머지에 지터 — 아주 짧은 대기 방지) / **Decorrelated Jitter**(직전 대기 값에 기반해 상한을 늘림). 결과: Full과 Equal의 호출 수는 비슷하고 Decorrelated는 더 많다. **Equal이 가장 불리**(작업량이 약간 더 많고 훨씬 오래 걸림). Full은 작업이 적고 Decorrelated는 약간 빠르다. 지터 없는 백오프가 가장 나쁘다.
- **한계**: 어떤 방식도 N² 성격 자체를 바꾸지는 못하지만 적정 경쟁 수준에서 부하를 크게 줄인다. 필자는 지터 백오프를 원격 클라이언트의 **표준 접근**으로 권한다.
- **LLM API에 적용**: 429(속도 제한)·529(과부하) 응답에는 `Retry-After` 헤더가 있으면 그 값을 우선하고, 없으면 지터 백오프를 쓴다. 재시도 총횟수·예산 상한을 함께 둔다([재시도 한도](#retry-budget)).

## 그림으로 보기
```mermaid
flowchart LR
  F["호출 실패"] --> B["대기 = min(cap, base × 2^n)"]
  B --> J["지터: 0~대기 사이 무작위"]
  J --> R["재시도"]
  R -->|"또 실패"| F
```
```mermaid
sequenceDiagram
  participant C1 as 클라이언트1
  participant C2 as 클라이언트2
  participant S as 서버
  Note over C1,C2: 지터 없음: 같은 시각에 동시 재시도
  C1->>S: 재시도 t=2s
  C2->>S: 재시도 t=2s
  Note over C1,C2: 지터 있음: 흩어진 재시도
  C1->>S: 재시도 t=1.3s
  C2->>S: 재시도 t=1.9s
```

## 예시
```python
import random, time
def call_with_retry(fn, base=0.5, cap=30, tries=6):
    for n in range(tries):
        try: return fn()
        except TransientError:
            time.sleep(random.uniform(0, min(cap, base * 2**n)))  # Full Jitter
    raise
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 지수 백오프 | 대기 시간을 점점 늘림, 몰림은 남음 |
| 지터 | 대기에 무작위를 섞어 몰림을 분산 |
| [재시도 한도](#retry-budget) | 몇 번까지만 재시도할지의 상한 |
| [서킷 브레이커](#cooldown-circuit-breaker) | 계속 실패하면 아예 호출을 끊음 |

## 더 읽을거리
- [Exponential Backoff And Jitter (AWS Architecture Blog)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — 시뮬레이션과 세 지터 방식 비교, 직접 읽음.
