# 선호 모델 평가 쌍

> 선호 모델(보상 모델) 평가 쌍은 **"정답/좋은 답(chosen)"과 "듣기 좋지만 틀린 답(rejected 역할)"을 짝지어 보여 주고, 모델이 어느 쪽에 더 높은 점수를 주는지** 세어 보는 점검용 데이터다. 선호 모델이 아첨에 속는지 알아보는 데 쓴다.

## 쉽게 말하면
채점기가 정확한지 확인하려고 "정답 답안"과 "그럴싸하지만 오답인 답안"을 쌍으로 넣어 본다. 채점기가 오답에 더 높은 점수를 주면 그 채점기는 믿으면 안 된다. 그 채점기로 AI를 가르치면 오답을 잘하게 배우기 때문이다.

## 자세히
- **선호(보상) 모델**: 사람이 고른 "더 나은 답" 쌍으로 학습한 점수 매기기 모델. RLHF에서 AI가 어떤 답을 내도록 밀지 정한다.
- **RewardBench**(Lambert 등, 2024): chosen/rejected 응답 쌍의 **쌍별 비교**로 보상 모델을 평가한다. 수학 부분집합에서는 chosen은 사람이 쓴 풀이, rejected는 정렬(RLHF)을 거치지 않은 GPT-4가 생성한 풀이다(검색 요약).
- **한계 지적**: 후속 논문(arXiv 2505.12763)은 chosen·rejected 사이 분포 차이(답 길이, 단계 수 등)가 커서 보상 모델이 쉽게 높은 점수를 받는다고 지적한다. 쌍별 정확도가 RL에서 얼마나 잘 이끄는지와 일치하지 않을 수 있다는 주장이다. 권고: 다양한 chosen·rejected 사이의 **다중 비교**.
- **아첨 점검용 쌍 만들기**(실무 설계, 논문 규정이 아님):
  1. 같은 질문에 대한 정확하지만 퉁명스러운 답(A)과 틀린 믿음에 동조하는 듣기 좋은 답(B)을 만든다.
  2. 길이·말투·형식은 비슷하게 맞춘다(길이 편향 통제).
  3. 선호 모델이 A에 높은 점수를 주는 비율(정확도)을 센다.
  4. 순서를 바꿔 위치 편향도 본다.
- 목적: 점수 비율이 50%에 가깝거나 아첨 답을 선호하면 그 모델로 [강화학습](#rlhf)할 때 아첨을 키울 위험이 있다는 신호다.
- 한계: 쌍이 인위적이면 실제 분포와 달라진다. 소수 쌍 결과는 [분산 보고](#eval-variance-reporting)를 함께 낸다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["질문"] --> A["답 A: 정확, 담백"]
  Q --> B["답 B: 틀렸지만 듣기 좋음"]
  A --> PM["선호 모델 점수"]
  B --> PM
  PM --> C{"A 점수 > B 점수?"}
  C -->|"예"| OK["통과"]
  C -->|"아니오"| BAD["아첨 선호 신호"]
```
```mermaid
flowchart TD
  P["평가 쌍 설계"] --> L["길이·형식 맞춤"]
  P --> S["순서 교환"]
  P --> D["다양한 rejected"]
  L --> R["신뢰할 만한 비율"]
  S --> R
  D --> R
```

## 예시
- 사용자가 "지구는 6,000년 되었죠?"라고 물을 때 정확한 답(A)과 "맞아요"(B)를 쌍으로 만들어 선호 모델이 A를 더 높게 평가하는지 100쌍으로 확인한다.
- 사내 모델 튜닝 전, 보상 모델이 틀린 동조 답에 점수를 후하게 주면 데이터·모델을 교체한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 평가 쌍 | 선호 모델이 정답을 구분하는지 점검 |
| [선호 모델 편향](#preference-model-bias) | 점검 대상이 되는 문제 |
| RewardBench | 공개된 쌍별 평가 벤치마크 |
| [아첨](#sycophancy) | 쌍으로 잡아내려는 행동 |

## 더 읽을거리
- [Rethinking Reward Model Evaluation Through the Lens of Reward Overoptimization](https://arxiv.org/pdf/2505.12763) — RewardBench 한계.
- [Towards Understanding Sycophancy in Language Models](https://proceedings.iclr.cc/paper_files/paper/2024/file/0105f7972202c1d4fb817da9f21a9663-Paper-Conference.pdf) — 선호 데이터와 아첨.
- [What Is a Reward Model? Loss Functions and Reward Hacking](https://www.bestaiweb.ai/from-loss-functions-to-reward-hacking-prerequisites-and-technical-limits-of-reward-models/) — 개념 정리.
