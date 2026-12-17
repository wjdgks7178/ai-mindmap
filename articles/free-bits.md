# free bits

> VAE 학습에서 잠재 변수 **그룹마다 KL이 λ nats 아래로 내려가도 이득이 없게** 목적함수를 바꾸는 기법. KL 가중치 스케줄 없이도 잠재 변수가 정보를 담도록 강제해 사후 붕괴를 피한다.

## 쉽게 말하면
식당에서 "손님 한 명당 최소 주문 1만 원"을 정하는 것과 같다. 주문이 그보다 적어도 어차피 1만 원으로 계산하니, 손님은 최소한 그만큼은 시켜(정보를 담아) 본전을 뽑으려 한다. 그 밑으로 줄여 봐야 아무 이득이 없다.

## 자세히
(Kingma 등 *Improved Variational Inference with Inverse Autoregressive Flow*, arXiv 1606.04934 부록 C.8 — **PDF 본문을 직접 읽음**)
- **문제 진술**: 수정하지 않은 하한으로 확률적 최적화를 하면 학습 초기에 재구성 항 log p(x|z)가 약해서 q(z|x) ≈ p(z)인 상태가 매력적이고, 이때 인코더 기울기의 신호 대 잡음비가 낮아 벗어나기 어려운 **안정적 균형**에 갇힌다. 앞선 해법은 KL 가중치를 여러 에폭에 걸쳐 0→1로 올리는 어닐링([KL annealing](#kl-annealing)).
- **제안**: 어닐링 스케줄에 의존하지 않고 **학습 내내 고정된 수정 목적함수**를 쓴다. 잠재 차원을 K개 그룹(공유 파라미터가 있는 특성 맵 또는 개별 차원)으로 나누고 다음을 최대화한다:

  L = E[log p(x|z)] − Σⱼ max(λ, E_배치[ D_KL(q(zⱼ|x) ‖ p(zⱼ)) ])

  그룹 j의 (미니배치 평균) KL이 λ보다 작으면 항이 상수 λ로 고정되어 **KL을 더 줄여도 이득이 없다.** 재구성 항은 잠재 정보가 많을수록 유리하므로 실제로는 모든 그룹에서 KL ≥ λ가 된다고 설명한다. 단위는 nats.
- **실험(논문)**: λ ∈ {0, 0.125, 0.25, 0.5, 1, 2, 4, 8}을 시험했고 **λ=0.125~2** 범위에서 CIFAR-10 비트/픽셀이 **0.1 nats 넘게** 개선됐다.
- **트레이드오프(해석)**: λ가 너무 크면 불필요한 정보를 강제로 담아 하한이 나빠지고, 그룹 단위로 하한을 거는 것이라 개별 차원의 정보는 보장하지 않는다. KL 가중치 어닐링과 병용도 가능.
- 이 노드의 이름은 "free bits"인데, 논문 본문 표현은 "free bits를 쓴 목적함수(objective with free bits)"다.

## 그림으로 보기
```mermaid
flowchart LR
    K["그룹 j의 KL"] --> M{"KL ≥ λ ?"}
    M -->|"예"| N["정상 KL 벌점"]
    M -->|"아니오"| F["벌점을 λ로 고정 → 더 줄여도 이득 없음"]
```
```mermaid
flowchart TD
    A["어닐링: 시간에 따라 가중치 변경"] --- B["free bits: 목적함수는 고정, 하한만 둠"]
    B --> C["스케줄 튜닝이 필요 없음"]
```

## 예시
```python
# 개념 코드: 그룹별 KL에 하한 적용
kl_per_group = kl.mean(0)             # [K]
kl_loss = torch.clamp(kl_per_group, min=lam).sum()
loss = recon + kl_loss
```
(`clamp`는 하한 아래에서 기울기를 0으로 만들어 논문 식의 max와 같은 효과를 낸다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [KL annealing](#kl-annealing) | 가중치를 시간에 따라 올림 |
| [β-VAE](#beta-vae) | KL 가중치를 고정 상수로 곱함 |
| [사후 붕괴](#posterior-collapse) | 해결 대상 |
| [capacity annealing](#capacity-annealing) | KL 목표 용량을 서서히 키움 |

## 더 읽을거리
- [Improved Variational Inference with Inverse Autoregressive Flow (arXiv 1606.04934)](https://arxiv.org/abs/1606.04934) — 부록 C.8 free bits 목적함수(PDF 직접 읽음).
- [Generating Sentences from a Continuous Space (arXiv 1511.06349)](https://arxiv.org/abs/1511.06349) — KL 어닐링(본문 직접 읽음).
