# Decorrelated Jitter

> **직전 대기 시간**을 바탕으로 다음 대기의 상한을 늘리는 지터 방식. 시도 횟수가 아니라 "이전에 실제로 기다린 시간"에 따라 범위가 커져 클라이언트마다 대기 경로가 서로 달라진다(상관관계가 줄어든다).

## 쉽게 말하면
Full Jitter가 "몇 번째 시도냐"로 상한을 정한다면, Decorrelated는 "방금 몇 초 기다렸냐"를 보고 다음 최대 대기를 정한다. 사람마다 대기 이력이 다르니 시간이 지날수록 서로 더 멀리 흩어진다.

## 자세히
(AWS Architecture Blog, "Exponential Backoff and Jitter" 기준)
- **정의(글)**: "Full Jitter와 비슷하지만 **직전 무작위 값에 기반해 최대 지터를 늘린다**."
- **널리 알려진 식**: `sleep = min(cap, random_between(base, sleep × 3))` — 이전 sleep의 3배까지 범위를 넓힌다(식 자체는 글 본문에서 텍스트로 확인되지 않고 해당 알고리즘으로 소개되는 형태).
- **성능 비교(글)**: OCC 경쟁 시뮬레이션에서 클라이언트의 호출 수는 Full·Equal이 비슷하고 **Decorrelated가 더 많다**. 완료 시간은 Full이 Decorrelated보다 **약간 더 걸린다**. 글은 "Decorrelated와 Full 중 무엇이 낫다고 말하기는 불분명하다"고 하면서도 둘 다 지터 없는 방식 대비 클라이언트 작업과 서버 부하를 크게 줄인다고 한다.
- **특징**: 한 번의 지연이 다음 지연에 영향을 줘 시도 횟수를 상태로 들고 있을 필요가 없고(직전 sleep만 저장), 클라이언트별 경로가 달라진다.
- **언제 고르나(일반)**: 완료 시간이 중요하고 약간의 추가 호출을 감수할 수 있을 때. 호출 수(서버 부하) 최소화가 우선이면 Full.
- **주의**: 상한(`cap`)을 반드시 두고, 총 재시도 횟수나 제한 시간도 둔다. 서버가 `Retry-After`를 주면 그 값을 우선한다([Retry-After 우선](#retry-after-priority)).

## 그림으로 보기
```mermaid
flowchart LR
    S0["sleep₀ = base"] --> S1["sleep₁ = rand(base, sleep₀×3)"]
    S1 --> S2["sleep₂ = rand(base, sleep₁×3)"]
    S2 --> S3["… 상한 cap까지"]
```

## 예시
```python
import random, time
sleep = base = 0.5
cap = 30
for attempt in range(8):
    try:
        return call_api()
    except RetryableError:
        sleep = min(cap, random.uniform(base, sleep * 3))
        time.sleep(sleep)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [Full Jitter](#full-jitter) | 시도 횟수로 상한 결정, 호출 수 적음 |
| Decorrelated Jitter | 직전 대기로 상한 결정, 경로 분산 |
| Equal Jitter | 가장 불리하다는 결과(글) |
| 지터 없음 | 몰림·낭비 최대 |

## 더 읽을거리
- [AWS: Exponential Backoff and Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — 세 방식 비교(열어서 읽음)
