# 원 사이클 정책 (1cycle)

> 학습률을 **한 번의 주기** 동안 작은 값에서 큰 최댓값까지 올렸다가 아주 작은 값까지 내리는 스케줄. 큰 학습률을 활용해 **훨씬 빨리 수렴**("super-convergence")하는 것이 목표다.

## 쉽게 말하면
등산에서 처음엔 천천히 올라 가며 체력을 준비하고(상승), 정상 부근에서 최대한 속도를 낸 뒤, 마지막엔 매우 천천히 내려오며 정밀하게 착지하는 일정이다. 한 번의 산행(주기)으로 끝낸다.

## 자세히
(Leslie Smith "Super-Convergence" arXiv 1708.07120 초록, PyTorch `OneCycleLR` 문서 2.15, 2026-12-16 확인.)
- 논문 주장: 큰 학습률을 쓰는 **단일 학습률 주기**로 표준 방법보다 **한 자릿수(약 10배)** 빠르게 학습하는 "super-convergence"가 나타난다. 큰 학습률 자체가 정규화 효과를 내므로 **다른 정규화는 줄여야** 균형이 맞는다고 주장. Hessian을 쓰지 않는 단순한 최적 학습률 추정법도 제시. CIFAR-10/100, MNIST, ImageNet과 ResNet·Wide ResNet·DenseNet·Inception에서 실험, 레이블 데이터가 적을수록 이득이 큰 경향.
- PyTorch 파라미터: `max_lr`(상한), `total_steps`(또는 epochs×steps_per_epoch), `pct_start`(상승 비율, 기본 0.3), `anneal_strategy`('cos' 기본/'linear'), `div_factor`(초기 lr = max_lr/25 기본), `final_div_factor`(최소 lr = 초기 lr/1e4 기본), `three_phase`(True면 논문처럼 3단계; 기본은 fastai식 2단계).
- 사용 주의: **매 배치마다 `step()`**을 호출한다(에폭 단위가 아님).
- 한계: 논문 수치는 해당 설정의 주장이며 모든 모델·대형 LLM에 그대로 적용된다는 근거는 아니다. 최대 학습률을 찾는 [학습률 스윕](#learning-rate-sweep)이 선행되는 경우가 많다(일반 관행).

## 그림으로 보기
```mermaid
flowchart LR
  A["초기 lr = max/25"] --> B["상승 30%<br/>max_lr까지"] --> C["코사인 하강"] --> D["최소 lr = 초기/1e4"]
```

## 예시
```python
sched = torch.optim.lr_scheduler.OneCycleLR(
    opt, max_lr=0.1, total_steps=total_steps, pct_start=0.3)
# 배치마다
opt.step(); sched.step()
```

## 헷갈리는 것과 비교
| 스케줄 | 특징 |
|---|---|
| [코사인 감쇠](#cosine-annealing) | 최대에서 시작해 감소 |
| 1cycle | 상승 후 감소(한 주기) |
| [워밍업](#learning-rate-warmup) | 초반 상승만 |

## 더 읽을거리
- [Super-Convergence (arXiv 1708.07120)](https://arxiv.org/abs/1708.07120) — 원 논문 초록.
- [PyTorch OneCycleLR](https://docs.pytorch.org/docs/2.15/generated/torch.optim.lr_scheduler.OneCycleLR.html) — 파라미터.
