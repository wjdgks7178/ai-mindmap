# 배달 로봇 에너지 효율

> 바퀴-다리 로봇이 다리만 쓰는 로봇보다 얼마나 적은 에너지로 멀리 가는지를 **운송비용(Cost of Transport, CoT)** 으로 재는 문제. ETH Zurich 실험에서 휠-다리 로봇은 8.3 km 모의 배달을 CoT 0.16(다리형 ANYmal 대비 약 53% 낮음)으로 달렸다.

## 쉽게 말하면
같은 짐을 같은 거리만큼 나를 때, 걸어서 가면 다리를 계속 들었다 놓아야 해서 힘이 많이 들고, 자전거를 타면 평지에서 훨씬 적게 든다. 바퀴-다리 로봇은 평지에선 자전거처럼, 계단·턱에서는 걷듯이 움직여 평균 에너지를 줄인다.

## 자세히
출처는 ETH Zurich의 *Learning Robust Autonomous Navigation and Locomotion for Wheeled-Legged Robots*(2024)와 이를 풀어 쓴 설명 글이다. 읽은 내용:
- **하드웨어**: 다리 끝에 구동 바퀴가 달린 4족, 다리 관절 12개 + 바퀴 4개. 라이다 3대·스테레오 카메라·GPS·5G 라우터·배달 상자. 평지 5.0 m/s 도달(하드웨어 한계 6.3 m/s).
- **계층 제어**: 높은 층의 항법 정책(10 Hz)이 속도 명령을 내고, 낮은 층의 보행 정책(50 Hz)이 관절·바퀴 목표를 낸다. 걸음걸이를 사람이 짜지 않았는데 평지에서는 굴러가고 계단·가파른 경사에서는 걷는 식으로 학습했다. 보행 정책은 [특권 학습](#privileged-learning-locomotion)으로 만들었다.
- **계층의 이점**: 한 덩어리 종단 학습은 10~20 m 경로에서 SPL 0.045였지만 계층 구조는 0.689.
- **배달 실험(Zurich)**: 13개 목표점, 총 8.3 km, 30분 넘는 주행, 사람 개입 최소. 평균 1.68 m/s로 다리형 ANYmal-C의 0.55 m/s의 약 3배.
- **에너지**: 운송비용 CoT 0.16(그림에는 0.17 표기)로 ANYmal의 0.34 대비 약 53% 낮다. 여기서 CoT는 기계적 출력 ÷ (무게×속도)이며 전력 소비 총량(Wh)이 아니다. 8.3 km 총 에너지 값은 확인 못 했다.
- **한계**: 의미 이해 없이 기하학적 항법, 높이 지도 시야 약 3 m, 새 지역마다 스캔과 손으로 그린 내비 그래프 필요, 20개 위치 기억(약 10 m)이 가득 차면 갇힐 수 있음.
- **주의**: 이 실험은 실제 로봇 주행이며 "모의 배달 임무"다. 상용 배달 서비스의 에너지·비용 수치가 아니다.

## 그림으로 보기
```mermaid
flowchart TB
  G["목표 지점·경로"] --> N["항법 정책 10 Hz<br/>속도 명령"]
  N --> L["보행 정책 50 Hz<br/>관절·바퀴 목표"]
  L --> F["평지: 굴러감"]
  L --> S["계단·경사: 걸음"]
  F & S --> E["낮은 운송비용 CoT 0.16"]
```

```mermaid
flowchart LR
  A["다리형 ANYmal-C<br/>0.55 m/s·CoT 0.34"] --> C["비교"]
  B["휠-다리<br/>1.68 m/s·CoT 0.16"] --> C
  C --> D["속도 약 3배<br/>CoT 약 53% 감소"]
```

## 예시
- 배달 로봇 도입 검토: 경로의 평지 비율이 높으면 휠-다리 형태가 유리하고, 계단·턱이 잦으면 다리 비중이 커진다.
- 지표 읽는 법: "CoT가 낮다"는 같은 무게·거리당 힘이 덜 든다는 뜻이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CoT(운송비용) | 무게·거리당 에너지 지표. 총 배터리 Wh와 다름 |
| [바퀴-다리 하이브리드](#wheel-legged-hybrid) | 형태 일반론 |
| [ANYmal](#anymal-robot) | 비교 대상인 다리형 기준 로봇 |
| [X2-N](#x2n-wheel-legged-humanoid) | 에너지는 정성적으로만 보고 |

## 더 읽을거리
- [Wheels, Legs, and Learned Navigation (설명 글)](https://takahiromiki.com/explainers/wheeled-legged-navigation/) — 직접 읽음.
- [Learning Robust Autonomous Navigation and Locomotion for Wheeled-Legged Robots (논문 PDF)](https://junja94.github.io/learning_robust_autonomous_navigation_and_locomotion_for_wheeled_legged_robots/assets/paper/AOW_preprint.pdf) — 검색 결과로 확인, 수치는 설명 글 기준.
