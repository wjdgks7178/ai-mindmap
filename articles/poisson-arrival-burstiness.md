# 푸아송 도착과 burstiness

> 부하 시험에서 요청을 **어떤 간격 분포로 보낼지**를 정하는 방법. 일정 간격(constant), 무작위 간격(Poisson), 몰려 오고 비는 정도를 조절하는 감마 분포(burstiness)가 있다. 실제 트래픽은 몰려 오므로 간격 분포를 현실에 맞춰야 서버가 정직하게 평가된다.

## 쉽게 말하면
식당에 손님이 정확히 1분마다 한 명씩 오면 직원은 편하다. 실제로는 한동안 안 오다가 단체 손님이 몰려 온다. 부하 시험에서 "몰려 오는 정도"를 흉내 내야 실제 점심시간에 버틸지 알 수 있다.

## 자세히
(NVIDIA AIPerf 문서 "Arrival Patterns: Simulating Realistic Traffic"을 2026-12-14에 읽었다.)
- **세 가지 도착 패턴**(`--request-rate`와 함께 사용)
  | 패턴 | 간격 | 쓰임 |
  |---|---|---|
  | constant | 정확히 1/rate초 | 기준선·재현 가능한 시험 |
  | poisson (AIPerf 기본) | 지수분포, 평균은 같고 자연스러운 변동 | 현실적인 부하 시험 |
  | gamma | 푸아송을 일반화, `smoothness`(감마 분포의 모양 k)로 조절 | 몰림/규칙성 조절 |
- **smoothness 값**: 1.0 미만은 몰렸다 비는 **bursty** 도착(스트레스 시험은 약 0.3~0.7), 1.0은 푸아송과 같고, 1.0 초과는 상수에 가까운 **부드러운** 도착(측정 잡음을 줄일 때 약 2.0~5.0)이다. 평균 도착률은 유지된다.
- **vLLM과의 대응**: 문서는 AIPerf의 `--arrival-smoothness`가 vLLM의 `--burstiness`에 해당하며 같은 값이면 같은 분포라 결과를 직접 비교할 수 있다고 밝힌다(vLLM 쪽 구현은 이 지도에서 직접 확인하지 못했다).
- **제약**: `--arrival-pattern`은 `--request-rate`가 있어야 하고, `--arrival-smoothness`는 gamma에서만 적용된다. `--request-rate` 없이 `--concurrency`만 쓰면 지연 없이 즉시 보내는 burst 모드가 된다.
- **의미(해석)**: 평균이 같아도 몰림이 크면 대기열이 길어져 꼬리 지연(p99)이 커진다. 운영 트래픽 로그에서 간격 분포를 보고 smoothness를 고르는 것이 좋다.

## 그림으로 보기
```mermaid
flowchart LR
  A["constant<br/>일정 간격"] --> D["서버 부하 시험"]
  B["Poisson<br/>무작위 간격"] --> D
  C["gamma k<1<br/>몰렸다 빔"] --> D
```
```mermaid
flowchart TD
  K{"smoothness k"} -- "k < 1" --> X["bursty: 꼬리 지연 악화"]
  K -- "k = 1" --> Y["Poisson"]
  K -- "k > 1" --> Z["규칙적: 잡음 감소"]
```

## 예시
```bash
# 초당 50건, 몰림이 있는 트래픽
aiperf profile --request-rate 50 --arrival-pattern gamma --arrival-smoothness 0.5 ...
```
- 업무: 평균 RPS가 같은 두 서버 설정이라도 bursty 트래픽에서 p99 TTFT가 어떻게 달라지는지 비교.
- 교육 소재: 동전 던지기 시뮬레이션으로 "무작위 도착은 우연히 몰린다"를 보여 주기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| request rate | 평균 초당 요청 수 |
| concurrency | 동시에 진행 중인 요청 수 상한 |
| burstiness | 도착이 몰리는 정도(분포의 모양) |
| [부하 시험](#serving-load-test) | 상위 개념 |

## 더 읽을거리
- [Arrival Patterns (NVIDIA AIPerf)](https://docs.nvidia.com/aiperf/latest/tutorials/load-patterns-scheduling/arrival-patterns-simulating-realistic-traffic) — constant·Poisson·gamma와 smoothness(직접 읽음).
