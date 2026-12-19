# MuJoCo 시작하기

> **MuJoCo**("Multi-Joint dynamics with Contact")는 관절로 이어진 구조가 환경과 접촉하며 움직이는 모습을 빠르고 정확하게 계산하는 **범용 물리 엔진**이다. 로봇·생체역학·강화학습 연구에 널리 쓰이며, 2021-10 구글 딥마인드가 인수해 무료로 풀었고 2022-05 오픈소스가 되었다.

## 쉽게 말하면
로봇 팔을 실제로 만들기 전에, 컴퓨터 안의 "물리 법칙이 있는 놀이터"에서 먼저 움직여 보는 도구다. 로봇의 뼈대·관절·모터를 글(XML)로 적어 주면, 시간을 아주 조금씩 흘려보내며 "중력이 당기고, 발이 땅을 밀고, 팔이 물체를 쥐는" 결과를 계산해 준다.

## 자세히
(2026-12-19, MuJoCo 공식 문서 Overview를 열어 읽고 정리. `pip install mujoco` 설치법은 이 페이지에 없어 확인하지 못함 — 공식 문서의 설치 항목을 보라)
- **정체**: C/C++ 라이브러리(C API). 원래 Roboti LLC가 개발. **파이썬 바인딩**이 C API 전체를 제공한다.
- **모델 파일**: 읽고 고치기 쉬운 XML인 **MJCF**로 기술하고, URDF도 불러올 수 있다. 내장 컴파일러가 실행용 `mjModel`을 만들고 시뮬레이션 상태는 `mjData`에 담는다. 컴파일된 MJB 파일은 버전 종속이라 XML로 보관하라고 권한다.
- **핵심 기능**: 일반화 좌표(관절 좌표)와 최적화 기반 접촉 동역학, 부드럽고 볼록한 접촉 모델(기본 뉴턴 솔버), 힘줄·구동기·센서, 변형체(flex), 플러그인. GPU 백엔드로 **MJX(JAX)**와 **MuJoCo Warp(NVIDIA Warp)**가 있다.
- **기본 루프(C 예제)**: `mj_loadXML`로 모델 적재 → `mj_makeData` → `mj_step(m, d)`를 시간이 다할 때까지 반복(한 번 호출이 한 시간 간격 전진).
- **뷰어**: MuJoCo Studio — 데스크톱 앱 또는 브라우저(WebAssembly, live.mujoco.org).
- **라이선스**: 문서는 저장소의 라이선스 파일로 링크만 한다(여기서 확인 못 함).
- **왜 처음 해 볼 만한가**: 설치가 가볍고 노트북에서 돈다. [병렬 시뮬레이션](#parallel-simulation)이나 [Isaac Lab](#isaac-lab)으로 가기 전의 입문 도구다.

## 그림으로 보기
```mermaid
flowchart LR
    X["MJCF/URDF 모델 파일"] --> L["mj_loadXML"] --> D["mj_makeData"] --> S["mj_step 반복"] --> V["뷰어로 확인"]
```
```mermaid
flowchart TD
    M["mjModel: 변하지 않는 구조"] --> ST["mj_step"]
    DD["mjData: 매 순간의 상태"] --> ST
    ST --> DD
```

## 예시
- 파이썬 의사 코드(개념 설명용, 정확한 API는 공식 문서 확인):
```python
import mujoco
m = mujoco.MjModel.from_xml_path("robot.xml")
d = mujoco.MjData(m)
for _ in range(1000):
    mujoco.mj_step(m, d)   # 시간을 한 칸 전진
```
- 교육 포인트: "시뮬레이션 = 같은 계산을 작은 시간 간격으로 계속 반복"이라는 직관을 코드 10줄로 보여 준다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MuJoCo | 가볍고 정확한 접촉 물리 엔진, 연구 표준 중 하나 |
| [Isaac Lab](#isaac-lab) | GPU 병렬·로봇 학습 프레임워크(시뮬레이터 위에 올라감) |
| [URDF·MJCF](#urdf-mjcf) | 로봇을 기술하는 파일 형식 |
| [Sim-to-real](#sim-to-real) | 시뮬레이션에서 배운 것을 현실로 옮기는 문제 |

## 더 읽을거리
- [MuJoCo 공식 문서 Overview](https://mujoco.readthedocs.io/en/stable/overview.html) — 정체·MJCF·핵심 기능·기본 루프.
