# 옵티마이저 계보

> 경사하강법에서 출발해 **관성(모멘텀)** 과 **좌표별 보폭 조절(Adagrad→RMSprop)** 이라는 두 갈래가 생겼고, 둘을 합친 것이 **Adam**, 규제를 분리한 것이 **AdamW**다. 각 옵티마이저는 앞선 옵티마이저의 **약점 하나**를 고친 결과다.

## 쉽게 말하면
산을 내려가는 방법이 진화해 온 이야기입니다. ① **발밑 경사만 보고 걷기**(SGD) → ② **관성으로 굴러가기**(모멘텀) → ③ **지형마다 걸음 폭 다르게**(Adagrad) → ④ **최근 지형만 기억**(RMSprop) → ⑤ **관성+지형별 폭 동시에**(Adam) → ⑥ **가지치기는 따로**(AdamW).

## 자세히
- **SGD**: 모든 파라미터에 같은 학습률. 조건수가 크면 지그재그로 느려진다([조건수 문제](#condition-number-gd-slowdown)).
- **모멘텀 / Nesterov**: 과거 기울기를 누적한 관성으로 지그재그를 줄여 반복 횟수를 κ에서 √κ 규모로 낮춘다([모멘텀](#momentum-heavy-ball), [Nesterov](#nesterov-momentum)).
- **Adagrad(2011)**: 파라미터별 **제곱 기울기 누적합**으로 나눠 **희소 특징**에 큰 보폭을 준다. 단점은 누적합이 커져 **학습률이 0으로 감소**([Adagrad](#adagrad)).
- **RMSprop(2012, 강의에서 소개)**: 누적합 대신 **지수 이동 평균**으로 유효 학습률을 유지([RMSprop](#rmsprop)).
- **Adam(2014)**: **모멘텀(1차 모멘트) + RMSprop(2차 모멘트) + 편향 보정**. 메모리가 적고 튜닝이 쉬워 기본 선택이 되었다([Adam 기초](#adam-optimizer-basics)).
- **AdamW(2017/ICLR 2019)**: 적응형 방법에서 **L2 규제와 가중치 감쇠가 다름**을 보이고 감쇠를 **분리**해 일반화를 개선([AdamW](#adamw-weight-decay)).
- **2계 방법**: [뉴턴법](#newton-method-optimization)은 헤시안을 써 곡률로 보정하지만 비용이 커서 근사(준뉴턴 등)로 쓴다.
- **직접 확인한 숫자(앞선 글들의 계산, 2027-01-02)**: 조건수 10,000 이차 함수에서 경사하강법 **70,811 스텝** vs 최적 모멘텀 **1,074 스텝**. 좌표 스케일이 1:1000인 문제에서 2,000스텝 후 SGD 노름 0.026 vs Adam 3.6e-46. 기울기가 계속 1일 때 1,000스텝 유효 학습률은 Adagrad 0.0032, RMSprop 0.100. 모두 **장난감 이차 함수** 결과이며 실제 신경망에서의 우열을 보장하지 않는다.
- **선택 요령(일반 경험칙)**: 트랜스포머·LLM은 AdamW가 사실상 기본, 비전 모델은 SGD+모멘텀도 여전히 강력. 학습률 스케줄·워밍업·클리핑이 옵티마이저 못지않게 중요하다.

## 그림으로 보기
```mermaid
flowchart LR
  SGD["SGD"] --> MOM["모멘텀"]
  MOM --> NES["Nesterov"]
  SGD --> ADG["Adagrad (2011)"]
  ADG --> RMS["RMSprop (2012)"]
  MOM --> ADAM["Adam (2014)"]
  RMS --> ADAM
  ADAM --> ADAMW["AdamW (2017)"]
```
```mermaid
flowchart TD
  P1["SGD의 약점: 지그재그"] --> S1["→ 모멘텀"]
  P2["같은 학습률의 한계"] --> S2["→ Adagrad"]
  P3["Adagrad의 학습률 소멸"] --> S3["→ RMSprop"]
  P4["둘 다 필요"] --> S4["→ Adam"]
  P5["Adam에서 감쇠가 왜곡"] --> S5["→ AdamW"]
```

## 예시
- 새 모델을 처음 학습할 때 AdamW + 워밍업 + 코사인 감쇠로 시작해 보고, 필요하면 SGD+모멘텀과 비교.
- 교육: 위 계보 표를 보고 "각 단계가 어떤 약점을 고쳤나"를 한 줄씩 말하게 하는 퀴즈.

## 헷갈리는 것과 비교
| 옵티마이저 | 고친 약점 | 남은 약점 |
|---|---|---|
| 모멘텀 | 지그재그 | 좌표별 스케일 차이 |
| Adagrad | 좌표별 스케일, 희소 특징 | 학습률 감소 |
| RMSprop | 학습률 감소 | 관성 없음 |
| Adam | 관성+스케일 | 감쇠·일반화 논쟁 |
| AdamW | 감쇠의 왜곡 | 메모리(상태 2개) |

## 더 읽을거리
- [Adam (arXiv 1412.6980)](https://arxiv.org/abs/1412.6980) — Adam 초록.
- [Why Momentum Really Works — Distill](https://distill.pub/2017/momentum/) — 모멘텀의 √κ 가속.
- [Decoupled Weight Decay Regularization (arXiv 1711.05101)](https://arxiv.org/abs/1711.05101) — AdamW.
