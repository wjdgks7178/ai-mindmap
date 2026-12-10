# GAE (일반화 어드밴티지 추정)

> 어드밴티지 추정의 **편향과 분산을 λ로 조절**하는 방법. PPO 구현은 GAE-λ를 쓰며 문서 기본 `lam`은 0.97이다.

## 쉽게 말하면
단기 결과만 보면 흔들리고(분산 큼), 장기 결과만 보면 느리고 부정확하다(편향 큼). λ는 둘 사이를 조절하는 다이얼이다.

## 자세히
(Spinning Up PPO 문서 직접 확인. 공식의 상세 유도는 읽지 않았다.)
- 문서: 구현은 **GAE-Lambda**로 어드밴티지를 계산하며 편향·분산을 절충한다.
- `lam`은 0과 1 사이, 보통 **1에 가깝게**, 기본 **0.97**.
- 어드밴티지는 A(s,a) = Q(s,a) − V(s)로 정의되며([가치 함수](#value-function)) 정책경사에서 핵심이다.
- λ가 크면 먼 미래 보상을 더 반영해 편향↓·분산↑, 작으면 반대(일반 성질).

## 그림으로 보기
```mermaid
flowchart LR
  L0["λ 작음"] --> B["편향 ↑ 분산 ↓"]
  L1["λ 큼"] --> V["편향 ↓ 분산 ↑"]
```

## 예시
`lam=0.97`로 시작해 학습이 불안정하면 값을 낮춰 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GAE | 어드밴티지 추정법 |
| 단순 리턴 | 분산 큼 |

## 더 읽을거리
- [OpenAI Spinning Up: PPO](https://spinningup.openai.com/en/latest/algorithms/ppo.html) — 직접 읽음.
- [OpenAI Spinning Up: Key Concepts in RL](https://spinningup.openai.com/en/latest/spinningup/rl_intro.html) — 직접 읽음.
