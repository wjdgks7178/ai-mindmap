# ANYmal

> ANYmal은 ETH Zurich 연구에서 나온 4족 보행 로봇으로, 2016년 설립된 스위스 ANYbotics가 산업 점검용 제품으로 상용화했다. 보행 강화학습 연구의 대표 실험 플랫폼이기도 하다.

## 쉽게 말하면
사람이 들어가기 위험한 발전소·광산·화학 설비를 대신 돌아다니며 눈(카메라)·귀(마이크)·온도계로 순찰하는 "로봇 경비견"이다. 연구자들에게는 새 보행 알고리즘을 실제 몸에 올려 보는 표준 시험대 구실을 한다.

## 자세히
- **출처와 회사**: ANYbotics는 2016년 ETH Zurich 4족 로봇 연구의 스핀오프로, Péter Fankhauser와 Hanspeter Fässler가 설립했다. 위키피디아 기준 직원 약 150명, 2023년 5월 시리즈 B 5천만 달러 투자, 2022년 IEEE 로보틱스·자동화 제품 혁신상.
- **세대**: 연구 논문에는 ANYmal-B·ANYmal-C가 등장한다(예: [특권 학습](#privileged-learning-locomotion) 논문). 산업 현장용 최신 모델 이름은 ANYmal D로 알려져 있으나, 이번에 연 공식 페이지에는 모델명·무게·치수가 적혀 있지 않았다.
- **공식 제품 페이지에서 확인한 사양**: 걷는 속도 0.75 m/s, 배터리 약 90~120분(약 2 km), 급속충전 100분에 70%·완충 3시간, IP67(방진·방수), 추가 적재 10 kg.
- **센서**: 20배 광학줌 카메라, 열화상(-40~550 °C), 팬틸트, 최대 3,790 lm 조명, 초음파 마이크(0~384 kHz), 360° 라이다, 깊이 카메라 6대와 원격조종 카메라 2대.
- **용도**: 전력·유틸리티, 광산, 석유·가스, 화학 설비의 시각·열·음향 점검, 가스 누출 감지(옵션).
- **연구 쪽**: ETH Zurich와 Oxford 등에서 강화학습 보행·휠-다리 변형 연구에 쓰인다. 휠을 단 ANYmal 변형이 [바퀴-다리 하이브리드](#wheel-legged-hybrid) 연구의 예로 거론된다.

## 그림으로 보기
```mermaid
flowchart LR
  E["ETH Zurich<br/>4족 로봇 연구"] -->|"2016 스핀오프"| A["ANYbotics"]
  A --> P["ANYmal 제품"]
  E --> R["연구용 ANYmal-B·C"]
  R --> L["강화학습 보행 논문"]
  P --> I["산업 점검<br/>전력·광산·화학"]
```

```mermaid
flowchart TB
  R["ANYmal"] --> S1["카메라·열화상"]
  R --> S2["초음파 마이크"]
  R --> S3["라이다·깊이 카메라"]
  S1 & S2 & S3 --> J["점검 보고<br/>이상 탐지"]
```

## 예시
- 변전소를 정해진 경로로 순찰하며 열화상으로 과열 설비를 찾고, 초음파 마이크로 누설음을 잡는다.
- 연구자가 시뮬레이터에서 학습한 보행 정책을 ANYmal에 올려 제로샷으로 시험한다(DARPA 지하 챌린지 사례).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ANYmal | 순찰·점검 특화 4족, IP67, 연구 플랫폼 겸용 |
| [X2-N](#x2n-wheel-legged-humanoid) | 휴머노이드↔휠 변신 로봇(약 28 kg) |
| [바퀴-다리 하이브리드](#wheel-legged-hybrid) | 형태 분류. ANYmal은 기본이 다리형 |

## 더 읽을거리
- [ANYbotics 제품 페이지](https://www.anybotics.com/robotics/anymal/) — 사양 직접 확인.
- [ANYbotics (Wikipedia)](https://en.wikipedia.org/wiki/ANYmal) — 회사 개요 직접 확인.
- [Learning Quadrupedal Locomotion over Challenging Terrain](https://ar5iv.labs.arxiv.org/html/2010.11251) — ANYmal-B·C 연구 사례.
