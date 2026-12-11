# Full Jitter

> 지수 백오프의 대기 상한 안에서 **0부터 상한까지 균등하게 무작위로** 기다리는 방식. 같은 시각에 실패한 클라이언트들의 재시도 시점을 넓게 흩뜨려 서버 몰림을 막는다.

## 쉽게 말하면
식당 문이 열리자마자 100명이 한꺼번에 밀려들면 줄이 엉킨다. "1~10분 사이 아무 때나 오세요"라고 제각기 다른 시각을 뽑게 하면 입장이 고르게 퍼진다. 상한 안에서 완전히 무작위로 정하는 것이 Full Jitter다.

## 자세히
(AWS Architecture Blog, Marc Brooker, "Exponential Backoff and Jitter", 2015-03-04 기준)
- **배경**: 낙관적 동시성 제어(OCC)에서 많은 클라이언트가 같은 행을 동시에 갱신하려 하면 한 라운드에 한 클라이언트만 성공해 **완료 시간이 경쟁자 수에 선형으로 늘고**, 전체 작업량은 **N²**로 늘어난다. 시뮬레이션은 평균 10ms·분산 4ms의 네트워크 지연을 가정했다.
- **지수 백오프만으로는 부족**: 실패마다 대기를 상수배로 늘려도(상한 있음) 호출이 점점 드물어질 뿐 **호출이 클러스터로 몰리는 문제**가 남는다. 경쟁이 줄지 않고 "아무도 경쟁하지 않는 시간"만 생긴다.
- **Full Jitter 공식(널리 알려진 형태)**: `sleep = random_between(0, min(cap, base × 2^attempt))`. (글의 식은 이미지로 제공되어 본문 텍스트에서는 확인되지 않았고, 이 식은 해당 글의 알고리즘으로 널리 소개되는 형태다.)
- **비교 결과(글)**: 클라이언트 작업량은 **Full과 Equal Jitter가 거의 같고 Decorrelated가 더 많다**. 지터 없는 지수 백오프는 **작업도 더 많고 시간도 더 오래 걸려** 그래프에서 뺄 정도다. Equal Jitter는 Full보다 약간 더 일하고 훨씬 오래 걸린다. Full과 Decorrelated는 Full이 작업량이 적고 시간은 약간 더 걸린다.
- **한계**: 어떤 방식도 N²라는 작업 구조 자체를 바꾸지는 않지만 적정 경쟁 수준에서 작업을 크게 줄인다. 글은 "지터가 있는 백오프는 구현 복잡도 대비 효과가 크므로 원격 클라이언트의 표준 접근"이라고 평가한다.
- **현황**: 2023년 갱신 주석은 대부분의 AWS SDK가 standard·adaptive 모드에서 지수 백오프와 지터를 지원한다고 한다.
- **Equal Jitter**: 백오프의 일부는 항상 유지하고 나머지에만 지터를 준다(아주 짧은 대기를 막으려는 의도).

## 그림으로 보기
```mermaid
flowchart LR
    F["실패"] --> C["상한 = min(cap, base × 2^attempt)"]
    C --> R["대기 = 0 ~ 상한 사이 균등 무작위"]
    R --> T["재시도"]
```
```mermaid
flowchart TB
    N["지터 없음: 모두 같은 시각에 재시도"] --> X["충돌 반복"]
    J["Full Jitter: 시각이 흩어짐"] --> Y["충돌 감소"]
```

## 예시
```python
import random, time
def full_jitter_sleep(attempt, base=0.5, cap=30):
    return random.uniform(0, min(cap, base * 2 ** attempt))

for attempt in range(6):
    try:
        return call_api()
    except RetryableError:
        time.sleep(full_jitter_sleep(attempt))
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 지수 백오프(지터 없음) | 대기를 두 배씩, 같은 시각 몰림 |
| Full Jitter | 0~상한 균등 무작위 |
| Equal Jitter | 상한의 절반 + 무작위 절반 |
| [Decorrelated Jitter](#decorrelated-jitter) | 직전 대기를 기반으로 상한을 늘림 |

## 더 읽을거리
- [AWS: Exponential Backoff and Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — 비교 실험(열어서 읽음)
- [Claude API errors](https://platform.claude.com/docs/en/api/errors) — SDK 재시도 동작(열어서 읽음)
