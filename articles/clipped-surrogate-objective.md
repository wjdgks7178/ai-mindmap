# 클립 대리 목적 함수 (PPO-Clip)

> [PPO](#ppo)의 핵심 식이다. 새 정책과 옛 정책의 **확률비**가 1±ε 범위를 벗어나면 이득을 잘라서, 한 번의 업데이트로 정책이 너무 멀리 가려는 유인을 없앤다.

## 쉽게 말하면
신입 사원이 성과 평가를 받고 일하는 방식을 바꾼다고 하자. "잘했던 방식을 더 하라"는 피드백을 받아도, 한 번에 20% 이상 바꾸면 보상(칭찬)을 더 주지 않는다. 그러면 과하게 바꿀 이유가 없어져 안정적으로 조금씩 나아진다. 클립이 그 "칭찬 상한선"이다.

## 자세히
(출처: OpenAI Spinning Up PPO 문서와 PPO 논문 초록을 열어 확인, 2026-12-05.)
- **논문**: Schulman 외, 2017(arXiv:1707.06347). PPO는 환경과 상호작용해 데이터를 모으고 대리 목적 함수를 SGD로 최적화하는 것을 번갈아 하며, 같은 데이터로 **여러 에폭의 미니배치 업데이트**를 가능하게 하는 새 목적 함수를 제안했다. TRPO의 장점을 갖되 구현이 더 단순하다고 주장한다.
- **식(Spinning Up 표기)**: `L = min( r·A , clip(r, 1−ε, 1+ε)·A )`, 여기서 `r = π_θ(a|s) / π_θk(a|s)`(새/옛 확률비), `A`는 어드밴티지(그 행동이 평균보다 얼마나 좋았나).
- **A > 0(좋은 행동)**: 확률을 올릴수록 목적이 커지지만 r > 1+ε이면 (1+ε)A에서 멈춘다.
- **A < 0(나쁜 행동)**: 확률을 내릴수록 커지지만 r < 1−ε이면 (1−ε)A에서 멈춘다.
- **ε**: 보통 0.2 안팎(범위 0.1~0.3).
- **주의**: 클립은 큰 업데이트를 *엄격히 막지 않는다*. 유인을 없앨 뿐이라 새 정책이 ε보다 멀리 갈 수 있다. KL 항도 하드 제약도 없다. Spinning Up 구현은 평균 KL이 `target_kl`(보통 0.01~0.05)을 넘으면 **조기 종료**를 안전장치로 둔다.
- **LLM 연결(일반 지식)**: [RLHF](#rlhf)에서 PPO가 쓰였다. 이후 GRPO 등 변형이 나왔다.

## 그림으로 보기
```mermaid
flowchart LR
  P["옛 정책 π_old"] --> R["확률비 r = π_new / π_old"]
  N["새 정책 π_new"] --> R
  R --> C["clip: 1−ε ~ 1+ε"]
  C --> M["min 으로 비관적 선택 × 어드밴티지 A"]
  M --> U["목적 함수 최대화"]
```
```mermaid
flowchart TD
  A{"어드밴티지 A"} -->|"A > 0"| U1["r 이 1+ε 넘으면 이득 고정"]
  A -->|"A < 0"| U2["r 이 1−ε 밑이면 이득 고정"]
```

## 예시
```python
import torch
def ppo_clip_loss(logp_new, logp_old, adv, eps=0.2):
    r = torch.exp(logp_new - logp_old)
    unclipped = r * adv
    clipped = torch.clamp(r, 1-eps, 1+eps) * adv
    return -torch.min(unclipped, clipped).mean()   # 최대화 → 손실은 음수
```
수치: A=+1, r=1.5, ε=0.2이면 min(1.5, 1.2)=1.2로 잘림.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PPO-Clip | 확률비를 잘라 유인 제거, 구현 단순 |
| [TRPO](#trpo) | KL 하드 제약 + 2차 최적화, 복잡 |
| [KL 발산](#kl-divergence) 패널티 | 거리를 손실에 직접 더함 |
| [중요도 샘플링](#importance-sampling) | 확률비 r의 이론적 근거 |

## 더 읽을거리
- [PPO 논문 (arXiv:1707.06347)](https://arxiv.org/abs/1707.06347) — 초록 열어 확인.
- [OpenAI Spinning Up — PPO](https://spinningup.openai.com/en/latest/algorithms/ppo.html) — 식·직관·target_kl 조기 종료(열어 확인).
