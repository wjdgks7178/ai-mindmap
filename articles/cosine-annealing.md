# 코사인 감쇠 (cosine annealing)

> 학습률을 **코사인 곡선 모양으로 부드럽게** 최댓값에서 최솟값까지 줄여 가는 스케줄. 처음엔 천천히, 중간엔 빠르게, 끝에선 다시 천천히 줄어든다.

## 쉽게 말하면
자동차가 목적지에 다가갈수록 속도를 줄이되 계단식으로 급브레이크를 밟지 않고 곡선을 그리며 부드럽게 줄이는 것과 같다. 끝에서는 아주 작은 보폭으로 정밀하게 안착한다.

## 자세히
(PyTorch `CosineAnnealingLR` 문서 2.15, SGDR 논문 arXiv 1608.03983 초록, 2026-12-16 확인.)
- 닫힌 식(SGDR 논문 형태, PyTorch 문서가 인용): η_t = η_min + ½(η_max − η_min)(1 + cos(T_cur·π / T_max)).
- PyTorch 파라미터: `T_max`(최대 반복 수), `eta_min`(최소 학습률, 기본 0). 구현은 재귀식으로 위 식을 근사하며, **SGDR의 주기적 재시작은 하지 않는다**("without restarts").
- SGDR(Loshchilov & Hutter): 코사인 감쇠를 주기적으로 **재시작(warm restart)** 하는 방법. 초록은 any-time 성능 개선과 CIFAR-10 에러 3.14%, CIFAR-100 16.21%를 보고한다(코사인이라는 용어는 초록에 없음).
- 흔한 조합: 처음 구간에 [워밍업](#learning-rate-warmup) 후 코사인 감쇠.
- 장점(일반 경험): 감쇠 시점을 정하는 하이퍼파라미터가 적고 많은 대형 모델 학습에서 널리 쓰인다.

## 그림으로 보기
```mermaid
flowchart LR
  A["η_max에서 시작"] --> B["중반에 가장 빠르게 감소"] --> C["η_min 근처에서 완만히 수렴"]
```

## 예시
```python
import torch
opt = torch.optim.SGD(model.parameters(), lr=0.1)
sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=100, eta_min=1e-5)
for epoch in range(100):
    train(); sched.step()
```

## 헷갈리는 것과 비교
| 스케줄 | 모양 |
|---|---|
| step decay | 계단식 감소 |
| 선형 감쇠 | 직선 감소 |
| 코사인 감쇠 | 부드러운 S자 감소 |
| SGDR | 코사인 + 주기적 재시작 |

## 더 읽을거리
- [PyTorch CosineAnnealingLR](https://docs.pytorch.org/docs/2.15/generated/torch.optim.lr_scheduler.CosineAnnealingLR.html) — 식과 파라미터.
- [SGDR (arXiv 1608.03983)](https://arxiv.org/abs/1608.03983) — warm restart.
