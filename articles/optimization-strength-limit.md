# 최적화 강도 제한

> 최적화 강도 제한은 선호(보상) 모델을 목표로 AI를 학습·선택할 때 **그 모델을 너무 세게 밀지 않도록** KL 페널티, 조기 종료, 후보 수(N) 제한 등으로 한도를 두는 방법이다. 지나치게 최적화하면 진짜 품질이 오히려 떨어진다.

## 쉽게 말하면
학생에게 "채점 기준표 점수만 높이라"고 계속 시키면 기준표의 허점을 파고드는 답안(점수는 높고 실력은 없는)을 만들기 시작한다. 그래서 "원래 쓰던 문체에서 너무 멀리 벗어나지 마라"는 고삐를 매 둔다.

## 자세히
Gao·Schulman·Hilton의 「Scaling Laws for Reward Model Overoptimization」(arXiv 2210.10760, ICML 2023) 초록과 검색 요약으로 확인했다.
- **실험 설계**: 사람 대신 고정된 큰 "금(gold) 보상 모델"을 진짜 선호의 대리로 두고, 그 라벨로 작은 **프록시 보상 모델**을 학습시킨다. 프록시를 최적화하면서 금 보상 모델 점수를 잰다.
- **발견**: 최적화 방식(강화학습 vs best-of-n 샘플링)에 따라 금 점수가 서로 다른 함수 형태를 따른다. 이 함수들의 계수는 보상 모델 파라미터 수에 따라 매끄럽게 변한다(초록). 초록은 강화학습에서 보상에 더하는 KL 페널티 계수를 언급한다. 2차 요약에는 처음엔 금 점수가 오르다가 최적 KL 예산을 넘으면 하락(Goodhart 붕괴)하며, 더 큰 프록시는 그 한계를 올리되 없애지는 못한다는 서술이 있다.
- **구체 공식**은 이번에 논문 본문에서 확인하지 못했다.
- **제한 방법**:
  - **KL 페널티**: 원래(참조) 모델과의 거리에 벌점을 줘 멀리 가지 않게 한다([KL 페널티](#kl-penalty)).
  - **조기 종료**: 별도 검증 보상(또는 사람 평가)이 떨어지기 시작하면 학습을 멈춘다.
  - **best-of-N의 N 제한**: N이 커질수록 프록시 보상을 더 세게 짜내므로 상한을 둔다([Best-of-N](#best-of-n)).
  - **보상 모델 앙상블·갱신**: 약점이 한 모델에 몰리지 않게 한다(일반 기법).
- **의미**: 보상이 오르는 곡선만 보지 말고 **독립적인 지표(사람 평가, 별도 모델)**로 같이 본다. [보상 해킹](#reward-hacking)을 알아채려면 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
  S["최적화 강도 ↑<br/>KL 거리·N 증가"] --> P["프록시 보상 ↑"]
  S --> G["진짜(금) 보상: 오르다 꺾임"]
  G --> L["한도에서 멈추기"]
```
```mermaid
flowchart TD
  C["강도 제어 수단"] --> K["KL 페널티"]
  C --> E["검증 지표로 조기 종료"]
  C --> N["N 상한"]
  C --> M["보상 모델 앙상블"]
```

## 예시
- RLHF 학습 중 보상 곡선은 계속 올랐는데 사람 평가에서 답이 장황하고 아첨조로 바뀌었다면 최적화가 과해진 신호다. 체크포인트를 되돌린다.
- 검색 결과 재정렬에 보상 모델을 쓸 때 N을 64로 잡을지 8로 잡을지 비교하려면 별도 사람 평가 100건으로 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 최적화 강도 제한 | 과최적화를 막는 한도 설정 |
| [보상 해킹](#reward-hacking) | 허점을 파고드는 행동 자체 |
| [선호 모델 평가 쌍](#pm-eval-pairs) | 보상 모델이 믿을 만한지 사전 점검 |
| [KL 페널티](#kl-penalty) | 강도 제한의 대표 수단 |

## 더 읽을거리
- [Scaling Laws for Reward Model Overoptimization (arXiv 2210.10760)](https://arxiv.org/abs/2210.10760) — 원 논문.
- [Scaling Laws for Reward Model Overoptimization in Direct Alignment Algorithms](https://proceedings.neurips.cc/paper_files/paper/2024/file/e45caa3d5273d105b8d045e748636957-Paper-Conference.pdf) — DPO 계열 확장.
- [Reward Modeling: Bradley-Terry Loss & Goodhart's Law](https://mlq.ai/academy/reinforcement-learning-and-post-training/reward-modeling-bradley-terry-and-reward-hacking/) — Goodhart 설명.
