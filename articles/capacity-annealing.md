# capacity annealing (Burgess)

> β-VAE에서 KL을 고정 가중치로 누르는 대신, **KL의 목표값 C를 0에서 점차 키우며 KL이 C에 머물도록 벌점**을 주는 방법. 정보 용량을 서서히 늘려 가며 잠재 요인을 하나씩 분리해 배우게 한다.

## 쉽게 말하면
작은 가방에 짐을 넣으라고 하면 가장 중요한 물건부터 담는다. 가방 크기(용량 C)를 조금씩 키우면 다음으로 중요한 물건이 차례로 들어온다. 처음부터 큰 가방을 주면 물건이 뒤죽박죽 섞여 들어간다.

## 자세히
(Burgess 등 *Understanding disentangling in β-VAE*, arXiv 1804.03599 — **PDF 본문 직접 읽음**)
- **목적함수(식 8)**: L = E_q[log p(x|z)] − γ · | D_KL(q(z|x) ‖ p(z)) − C |. KL이 목표 C에서 벗어나면 절대값만큼 벌점(γ 배). **원래 β-VAE의 고정 β×KL 항을 대체**한다.
- **직관**: β가 큰 β-VAE는 병목 용량을 억눌러, 데이터 로그우도에 가장 크게 기여하는 요인부터 축에 정렬해 담는다. 논문은 학습이 진행되며 총 정보 용량 C를 늘리면 **초기 용량은 재구성에 가장 기여하는 요인(예: 물체 위치·크기)에 먼저 배분되고, 이후 용량이 늘수록 다른 요인이 차례로 추가**되며 이미 배운 요인의 분리가 유지된다고 설명한다.
- **스케줄·설정(부록 A.2)**: dSprites에서 **C를 0에서 25 nats까지 100,000 반복 동안 선형으로 증가**, CelebA는 50 nats까지. **γ = 1000**(실제 KL이 목표 C 근처에 머물 만큼 크게 잡음). 옵티마이저 Adam, 학습률 5e-4.
- **결과(논문 주장)**: 색이 있는 dSprites에서 모든 변화 요인이 분리되어 학습되고 복원 품질도 좋다. 원래 β-VAE보다 **분리와 복원 충실도를 함께** 개선한다고 결론.
- **KL annealing과 구분**: [KL annealing](#kl-annealing)은 KL **가중치**를 0→1로 올려 사후 붕괴를 피하고 ELBO로 돌아간다. capacity annealing은 KL **목표값**을 올리며 용량 조절이 목적(분리 표현)이다. [free bits](#free-bits)는 KL의 하한을 둔다.
- 주의(해석): 분리 표현의 달성은 데이터·시드에 민감하다는 비판이 있다 → [비지도 분리 불가능성](#disentanglement-impossibility).

## 그림으로 보기
```mermaid
flowchart LR
    C0["C = 0"] --> C1["C 증가: 위치·크기부터"] --> C2["C 더 증가: 모양·색 추가"] --> C3["C = 25 nats"]
```
```mermaid
flowchart TD
    A["KL"] --> D{"KL vs 목표 C"}
    D -->|"벗어남"| P["γ × |KL − C| 벌점"]
    D -->|"근처"| O["재구성 항 위주로 학습"]
```

## 예시
```python
C = min(C_max, C_max * step / 100_000)   # 0 → 25 nats
loss = recon + gamma * (kl - C).abs()
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [β-VAE](#beta-vae) | KL 가중치를 고정 |
| [KL annealing](#kl-annealing) | 가중치 0→1, 목적 사후 붕괴 방지 |
| [free bits](#free-bits) | KL 하한 |
| [분리 표현](#disentangled-representation) | 이 방법의 목표 |

## 더 읽을거리
- [Understanding disentangling in β-VAE (arXiv 1804.03599)](https://arxiv.org/abs/1804.03599) — 식 8, 스케줄, γ=1000(본문 직접 읽음).
