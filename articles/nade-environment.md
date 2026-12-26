# NADE(자연·적대적 주행 환경)

> 자율주행 안전 시험용 시뮬레이션 환경. 평범한 주행(자연적, naturalistic)을 바탕으로 하되 주변 차량이 위험한 상황을 더 자주 만들도록 만들어(적대적, adversarial) 희귀한 사고를 훨씬 빨리 만나게 하는 방식.

## 쉽게 말하면
평범한 도로를 100만 km 달려도 사고 직전 상황은 거의 안 만난다. 그래서 시험장 곳곳에 "가끔 이상하게 운전하는 차"를 심어 위험한 장면이 더 자주 나오게 한다. 단, 너무 억지스러우면 현실과 달라지므로 **평소 분포를 기준으로 삼고 위험한 순간에만 확률을 올린다**는 점이 핵심이다(개념 설명).

## 자세히
(근거 수준: **NADE라는 이름과 정의를 직접 확인하지 못했다.** NADE의 원 논문으로 짐작되는 Feng 외 2021(Nature Communications)과 Nature 논문 페이지는 열리지 않았다(503). 아래는 직접 읽은 자료에서 확인된 부분과 해석을 구분해 적는다.)
- **확인된 것(저장소·보도)**:
  - **Dense reinforcement learning(D2RL)**: Feng 외, *Nature* 615, 620–627(2023, 보도 2023-03). 안전에 중요하지 않은 구간을 **훈련 데이터에서 제거**하고 위험한 순간 위주로 신경망을 학습한다.
  - 시험 구성은 **혼합 현실**: 자율주행차는 실제, 주변 교통은 가상. 가상 차량이 희귀하고 어려운 시나리오를 만들도록 학습된다(예: 빨간불 무시).
  - 보도 주장: 시험에 필요한 주행 거리를 **99.99%** 줄이고 "수천 배" 가속한다. 실제 주행만으로는 이런 사건을 만나려면 수억~수천억 마일이 필요하다. 시험장은 Mcity(앤아버)와 ACM(입실랜티).
  - 공개 코드는 SUMO 시뮬레이터에서 **NDE(자연적 주행 환경)**와 D2RL 시험을 비교한다. 2차선 400 m 고속도로 구간, 지표는 TTC, PET, 범퍼 간 거리, 충돌률·유형·심각도. NDE 시험은 약 72,000 코어시간이 든다고 명시된다.
- **NADE 설명(해석, 미확인)**: 이름 그대로 자연적 환경(NDE)에서 출발해 위험 상황의 확률을 높인 적대적 환경이라는 취지로 읽히며, D2RL 이전 접근이었을 가능성이 있다. 검색 결과는 Feng 외 2021 *Nature Communications* "Intelligent driving intelligence test for autonomous vehicles with naturalistic and adversarial environment"를 근원으로 가리키지만 내용은 확인하지 못했다.
- **핵심 개념**: 위험이 드문 문제 — "희귀성의 저주"(curse of rarity) — 를 피하려고 **확률을 일부러 왜곡해 위험 장면을 늘리고 그만큼 통계적으로 보정**하는 아이디어가 쓰인다(중요도 표집, 해석).
- **주의**: 가상 차량이 지나치게 공격적이면 현실에서 안 일어날 사고를 시험하게 되므로 자연적 분포와의 거리를 관리해야 한다(해석).

## 그림으로 보기
```mermaid
flowchart LR
  N["자연적 주행 분포 NDE"] --> A["위험 순간에 확률 상향<br/>적대적 요소"]
  A --> E["NADE: 희귀 사건 빈도 증가"]
  E --> T["자율주행 시험 가속"]
```
```mermaid
flowchart TD
  P["안전 시험 문제"] --> P1["희귀성의 저주: 위험 사건이 드묾"]
  P --> P2["해법: 위험 구간 중심 학습·시험(D2RL)"]
  P2 --> P3["시험 거리 99.99% 절감 주장"]
```

## 예시
고속도로 2차선 400 m 구간에서 일반 주행(NDE)만 돌리면 충돌이 거의 안 나와 막대한 컴퓨팅이 든다(약 72,000 코어시간). 위험한 끼어들기 상황 위주로 학습한 가상 차량(D2RL)을 쓰면 같은 신뢰도의 결과를 훨씬 적은 시뮬레이션으로 얻는다는 것이 논문의 주장이다(저장소·보도 기반 설명).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NDE | 평범한 주행 분포를 따르는 환경 |
| NADE | NDE에 적대적 요소를 더한 환경(해석) |
| D2RL | 위험 순간 데이터만 학습한 가상 차량으로 시험(Nature 2023) |
| [희귀성의 저주](#curse-of-rarity) | 이 방법들이 푸는 문제 |

## 더 읽을거리
- [Simulated terrible drivers cut the time and cost of AV testing (ScienceDaily, 2023-03)](https://www.sciencedaily.com/releases/2023/03/230322140354.htm) — D2RL 시험 개요(직접 읽음).
- [michigan-traffic-lab/Dense-Deep-Reinforcement-Learning (GitHub)](https://github.com/michigan-traffic-lab/Dense-Deep-Reinforcement-Learning) — 코드·실험 설정(직접 읽음).
- [Curse of rarity for autonomous vehicles (Nature Communications 2024)](https://www.nature.com/articles/s41467-024-49194-0) — 열지 못함(503). 검색 결과로만 확인.
