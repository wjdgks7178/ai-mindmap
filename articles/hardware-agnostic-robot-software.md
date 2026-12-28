# 하드웨어 비종속 로봇 소프트웨어

> 응용·제어 소프트웨어가 특정 모터·센서·제조사에 묶이지 않도록, 사이에 **하드웨어 추상화 계층**을 두는 설계. ROS 2의 `ros2_control`이 대표 예다.

## 쉽게 말하면
프린터 드라이버와 같다. 워드 프로그램은 어느 회사 프린터인지 몰라도 "인쇄"만 시키고, 드라이버가 기종별 차이를 흡수한다. 로봇에서는 "관절 3을 이 위치로"라고 명령하면 아래 계층이 CAN·EtherCAT·벤더 SDK 같은 통신 차이를 감춰 준다.

## 자세히
ros2_control 공식 문서(Rolling)에서 직접 확인한 구조:
- **Controller Manager**: 컨트롤러를 불러오고 켜고 끄며, 컨트롤러가 요구하는 인터페이스와 하드웨어가 주는 인터페이스를 맞춘다. 제어 루프 `update()`는 "하드웨어 읽기 → 활성 컨트롤러 갱신 → 결과 쓰기" 순서.
- **Resource Manager**: `pluginlib`로 하드웨어 컴포넌트 플러그인을 로드하고 수명 주기와 상태·명령 인터페이스를 관리한다(`read()`·`write()`).
- **Controllers**: 기준값과 측정값의 오차로 입력을 계산하는 플러그인.
- **하드웨어 컴포넌트 3종**: System(다자유도, 예: 산업용 로봇), Actuator(1자유도 모터), Sensor(읽기 전용, 엔코더·힘센서).
- 하드웨어는 URDF의 `<ros2_control>` 태그로 기술한다.
- **정책 연결(검색 결과 요약)**: MuJoCo Playground 논문은 여러 벤더 SDK를 하드웨어 인터페이스로 감싸 서로 다른 RL 정책을 같은 프로세스에서 하드웨어·시뮬레이션 모두에서 실행한 예를 든다. LeRobot용 서드파티 어댑터 lerobot_ros2도 있으나, 한 정책이 로봇 간에 그대로 돈다는 공식 문서는 못 찾았다.
- **한계**: "같은 정책, 다른 로봇"은 관절 이름·보정·제어 주기가 맞아야 성립한다. 추상화는 통신 차이를 감출 뿐 [몸체 차이](#cross-embodiment-learning)(운동학·작업 공간)는 없애지 못한다. 교차 로봇 전이를 측정한 연구는 이번 검색에서 확인하지 못했다.

## 그림으로 보기
```mermaid
flowchart TB
  APP["응용·정책<br/>내비·조작·RL"] --> C["컨트롤러"]
  C --> CM["Controller Manager"]
  CM --> RM["Resource Manager"]
  RM --> H1["하드웨어 컴포넌트 A<br/>CAN"]
  RM --> H2["하드웨어 컴포넌트 B<br/>EtherCAT"]
  RM --> H3["하드웨어 컴포넌트 C<br/>벤더 SDK"]
```

```mermaid
flowchart LR
  R["read 하드웨어 상태"] --> U["update 컨트롤러"]
  U --> W["write 명령"]
  W --> R
```

## 예시
- 같은 보행 정책 코드를 시뮬레이터(가상 하드웨어 컴포넌트)와 실제 로봇(실제 컴포넌트)에서 컴포넌트만 바꿔 실행한다.
- 새 팔로 교체할 때 URDF의 `<ros2_control>` 설정과 플러그인만 바꾸고 상위 응용은 유지한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ROS 2 | 로봇 미들웨어 전체. ros2_control은 그중 제어·하드웨어 계층 |
| [교차 몸체 학습](#cross-embodiment-learning) | 데이터·정책을 몸체 간 옮김. 이쪽은 소프트웨어 인터페이스 |
| [혼합 로봇 군집 창고](#mixed-fleet-warehouse) | 여러 로봇을 운영 수준에서 묶음 |

## 더 읽을거리
- [ros2_control Getting Started](https://control.ros.org/rolling/doc/getting_started/getting_started.html) — 직접 읽음.
- [MuJoCo Playground (arXiv 2502.08844)](https://arxiv.org/pdf/2502.08844) — 검색 요약만 확인.
- [lerobot_ros2 PR #40](https://github.com/KevinEppacher/lerobot_ros2/pull/40) — 검색 요약만 확인.
