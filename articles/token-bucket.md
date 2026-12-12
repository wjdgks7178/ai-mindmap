# 토큰 버킷

> 토큰 버킷은 **"통에 토큰이 일정 속도로 차오르고, 요청 하나가 토큰을 쓰는"** 속도 제한 알고리즘이다. 통이 가득 차 있으면 순간적으로 몰려도(버스트) 허용하고, 길게 보면 평균 속도를 넘지 못하게 한다. LLM API의 rate limit이 이 방식이다. (여기서 "토큰"은 LLM 토큰이 아니라 통 속의 허용 쿠폰이다.)

## 쉽게 말하면
놀이공원의 **자유이용권 쿠폰 통**을 상상해 보자. 통에는 쿠폰이 1초에 한 장씩 채워지고 최대 60장까지 쌓인다. 놀이기구를 탈 때 쿠폰을 낸다. 한참 안 탔으면 60장이 쌓여 있어 한꺼번에 여러 개를 탈 수 있지만, 다 쓰면 1초에 한 장씩만 탈 수 있다. "정각마다 0으로 초기화"되는 방식이 아니라 **계속 조금씩 채워진다**는 점이 핵심이다.

## 자세히
- **두 매개변수**(Wikipedia): 채우는 속도 r(1/r초마다 토큰 1개)와 통 크기 b(가득 차면 넘치는 토큰은 버림). 요청이 n 토큰을 필요로 할 때 통에 n개 이상이면 n개를 빼고 통과, 모자라면 아무것도 빼지 않고 **부적합** 처리한다. 부적합 요청은 버리거나, 줄 세우거나, 표시만 해서 보낸다.
- **버스트 한도**: 장기 평균은 r로 제한되고, 통 깊이 b가 평균을 넘는 순간 트래픽의 양을 정한다(`Tmax = b/(M−r)`, M은 최대 전송 속도).
- **리키 버킷(leaky bucket as a meter)** 은 거울상으로 같은 판정을 내린다. 반면 "큐로서의 리키 버킷"은 버스트 없는 고른 출력을 만드는 셰이핑용이다(Wikipedia).
- **Claude API의 사용**(공식 문서, 2026-12 확인): "API는 토큰 버킷 알고리즘으로 속도 제한을 하며, 용량이 고정 간격 초기화가 아니라 최대 한도까지 **계속 채워진다**". 한도는 RPM(분당 요청), ITPM(분당 입력 토큰), OTPM(분당 출력 토큰)이며 초과하면 429와 `retry-after` 헤더(기다릴 초)를 준다. 60 RPM이 초당 1건처럼 짧은 구간으로 집행될 수 있어 짧은 몰림도 429가 날 수 있다.
- **캐시 읽기 토큰은 ITPM에 안 센다**: 캐시에서 읽은 입력 토큰은 제외, 새로 쓴 입력과 캐시 생성만 센다. 한도 2,000,000 ITPM에 캐시 적중 80%면 실질 1,000만 입력 토큰/분을 처리할 수 있다는 예가 문서에 있다.

## 그림으로 보기
```mermaid
flowchart LR
  R["일정 속도로<br/>토큰 충전"] --> B[("버킷<br/>최대 b개")]
  Q["요청 n 토큰"] --> C{"버킷 ≥ n ?"}
  B --> C
  C -- 예 --> OK["통과, n개 차감"]
  C -- 아니오 --> NO["429 대기·재시도"]
```
```mermaid
sequenceDiagram
  participant App as 앱
  participant API as API 버킷
  App->>API: 요청 몰림 (버킷 가득)
  API-->>App: 모두 통과 (버스트)
  App->>API: 계속 요청 (버킷 비어 감)
  API-->>App: 429 + retry-after
  App->>API: 대기 후 재시도 (충전된 만큼 통과)
```

## 예시
```python
import time
class TokenBucket:
    def __init__(s, rate, cap): s.rate, s.cap, s.t, s.last = rate, cap, cap, time.time()
    def allow(s, n=1):
        now = time.time(); s.t = min(s.cap, s.t + (now - s.last) * s.rate); s.last = now
        if s.t >= n: s.t -= n; return True
        return False
```
호출 쪽에서 이 버킷으로 스스로 속도를 맞추면, 429를 받고 재시도하는 횟수가 줄어든다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 토큰 버킷 | 버스트 허용, 평균 속도 제한 |
| 고정 창(fixed window) | 정각마다 초기화. 경계에서 두 배 몰릴 수 있다 |
| [램프 한도](#ramp-limit) | 사용량이 *늘어나는 속도*를 제한(Anthropic) |
| [재시도·백오프](#rate-limit-retry) | 429를 받은 뒤의 대응법 |
| [LLM API 속도 제한](#llm-api-rate-limits) | 이 알고리즘을 쓰는 실제 서비스 |

## 더 읽을거리
- [Token bucket — Wikipedia](https://en.wikipedia.org/wiki/Token_bucket) — r·b, 적합성 판정, 리키 버킷 비교(열어 확인)
- [Claude API Rate limits](https://platform.claude.com/docs/en/api/rate-limits) — 토큰 버킷 채택, RPM·ITPM·OTPM, 헤더(열어 확인)
