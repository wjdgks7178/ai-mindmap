# Isaac Lab

> **Isaac Lab**은 NVIDIA의 오픈소스 **로봇 학습 프레임워크**다. 강화학습·모방학습·모션 계획을 GPU로 빠르게 돌릴 수 있게 해 주며, 로봇·센서·환경을 공통 형식으로 다룬다. 라이선스는 BSD-3-Clause(일부 Apache-2.0).

## 쉽게 말하면
MuJoCo가 "물리 놀이터"라면 Isaac Lab은 그 위의 "로봇 훈련 학원"이다. 수천 개의 가상 로봇을 한꺼번에 GPU에서 돌려 시행착오 경험을 몰아서 쌓고, 로봇 종류별 과제(걷기·집기·길 찾기)가 미리 준비되어 있다.

## 자세히
(2026-12-19, Isaac Lab 공식 문서 첫 페이지를 열어 읽고 정리. 설치 사양·성능 수치는 확인하지 못함)
- **정의**: 강화학습, 시연으로부터의 학습, 모션 계획을 지원하는 통합·모듈형 로봇 학습 프레임워크.
- **시뮬레이터**: 사실적 장면·RTX 렌더링을 위해 **Isaac Sim** 위에서 돌릴 수 있고, 전체 Isaac Sim 설치 없이 **Newton 물리 백엔드**로 단독 실행도 가능하다. GPU 가속 물리는 PhysX와 Newton, OvPhysX 백엔드를 제공. 카메라 렌더링은 Newton Warp·RTX 렌더러로 벡터화.
- **버전 3.0**: 자산·센서·장면 API를 공유하는 **다중 백엔드 구조**가 추가됐다(문서 기준).
- **관련 도구**: Isaac Lab Mimic(합성 데이터 생성), SkillGen(자동 시연 생성), 휴머노이드 모방 예제, 도메인 랜덤화, 클라우드 배포.
- **과제(환경)**: 고전 제어, 고정 팔·손재주 조작, 다리 보행, 내비게이션.
- **지원 로봇 예**: Cartpole·Humanoid·Ant, UR10·Franka·Allegro·Shadow Hand, ANYmal B/C/D·Unitree A1/Go1/Go2·Boston Dynamics Spot, Unitree H1/G1.
- **연결**: 수천 환경을 한꺼번에 돌리는 [병렬 시뮬레이션](#parallel-simulation)과, 현실 격차를 줄이는 [도메인 랜덤화](#domain-randomization)가 이 프레임워크의 핵심 사용법이다.

## 그림으로 보기
```mermaid
flowchart TD
    IL["Isaac Lab<br/>과제·로봇·학습 도구"] --> P1["PhysX / Newton 물리"]
    IL --> P2["Isaac Sim 렌더링"]
    IL --> RL["강화학습·모방학습"]
```
```mermaid
flowchart LR
    E["수천 개 병렬 환경"] --> G["GPU에서 동시 계산"] --> R["빠른 경험 축적"] --> PO["정책 학습"] --> D["현실 로봇에 배포"]
```

## 예시
- 사족 보행 로봇이 울퉁불퉁한 지형에서 걷는 정책을 가상에서 학습한 뒤 실제 로봇에 옮긴다(일반적 활용 예).
- 교육 포인트: "AI가 로봇을 가상 학원에서 먼저 가르친다 — 그 학원을 만드는 도구"로 소개.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Isaac Lab | 로봇 학습 프레임워크(과제·학습 도구 포함) |
| Isaac Sim | 렌더링·물리 시뮬레이터 플랫폼(Isaac Lab의 기반 중 하나) |
| [MuJoCo](#mujoco-quickstart) | 가볍고 정확한 물리 엔진 |
| [병렬 시뮬레이션](#parallel-simulation) | 환경을 수천 개 동시에 돌리는 기법 |

## 더 읽을거리
- [Isaac Lab 공식 문서](https://isaac-sim.github.io/IsaacLab/main/index.html) — 기능·지원 로봇·라이선스 개요.
