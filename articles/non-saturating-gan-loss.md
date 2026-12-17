# 비포화 GAN 손실 (non-saturating loss)

> 생성자를 `log(1 − D(G(z)))`를 **최소화**하는 대신 `log D(G(z))`를 **최대화**하도록 학습시키는 방식. 학습 초반에 판별자가 가짜를 확신하고 거절할 때도 생성자가 **충분한 기울기**를 받는다.

## 쉽게 말하면
선생님이 초반에 "0점!"만 외치며 이유를 안 알려 주면(기울기 소실) 학생은 어디를 고쳐야 할지 모른다. 비포화 손실은 "합격선까지 **얼마나 멀었는지**"를 크게 알려 주는 채점 방식이다.

## 자세히
(Goodfellow 등 *Generative Adversarial Nets*, arXiv 1406.2661 — **PDF 본문 직접 읽음**)
- **원래 식(식 1)**: min_G max_D E[log D(x)] + E[log(1 − D(G(z)))].
- **문제(논문 서술)**: 식 1은 G가 학습하기에 기울기가 충분하지 않을 수 있다. 학습 초기 G가 나쁠 때 D는 가짜 샘플을 훈련 데이터와 명백히 달라서 높은 확신으로 거절하며, 이때 log(1−D(G(z)))가 **포화(saturate)**된다.
- **해법**: G가 log(1−D(G(z)))를 최소화하는 대신 **log D(G(z))를 최대화**한다. 논문은 이 목적이 **G와 D 동역학의 고정점은 같으면서 학습 초기에 훨씬 강한 기울기**를 준다고 쓴다.
- **직접 계산(수식 검산)**: 판별자 출력 D = σ(a)일 때 로짓 a에 대한 기울기 크기는 원래 손실이 **D**, 비포화 손실이 **1−D**다. 가짜를 거의 확실히 거절하는 상태(a=−6, D≈0.0025)에서 원래 손실의 기울기는 **0.0025**, 비포화는 **0.9975**로 약 400배 차이. D=0.5이면 둘 다 0.5.
- **학습 절차(논문)**: D를 완전히 최적화하는 것은 계산상 불가능하고 과적합 위험이 있어 **D를 k스텝, G를 1스텝** 번갈아 갱신한다(Algorithm 1). G가 충분히 천천히 변해야 D가 최적에 가깝게 유지된다. 단점으로, D와 G를 잘 동기화해야 하며 G를 D 갱신 없이 너무 많이 학습시키면 많은 z를 같은 x로 붕괴시키는 **"Helvetica 시나리오"**가 생긴다고 쓴다 → [모드 붕괴](#gan-mode-collapse).
- 한계(해석): 비포화 손실은 더 이상 원래 minimax 게임의 JS 발산 최소화와 같지 않다. 이 이론적 간극은 이후 [f-GAN](#f-divergence-gan)·[WGAN](#wgan) 논의의 배경이다.

## 그림으로 보기
```mermaid
flowchart TD
    A["초기: D가 가짜를 확신 거절 (D≈0)"] --> B["log(1−D): 기울기 ≈ D → 거의 0"]
    A --> C["−log D: 기울기 ≈ 1−D → 큼"]
    C --> G["생성자가 빠르게 개선"]
```
```mermaid
flowchart LR
    S["k번 D 갱신"] --> T["1번 G 갱신"] --> S
```

## 예시
```python
# 판별자 출력 logits d_fake 에 대해
loss_G_saturating     =  torch.log(1 - torch.sigmoid(d_fake)).mean()
loss_G_non_saturating = -torch.log(torch.sigmoid(d_fake)).mean()   # 실무 기본
# 실제 구현은 F.binary_cross_entropy_with_logits(d_fake, ones) 사용
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 원래 minimax 손실 | 초반 기울기 소실 |
| [WGAN](#wgan) | 거리 자체를 바꿈 |
| [GAN 훈련 딜레마](#gan-training-dilemma) | 판별자가 너무 강하거나 약할 때의 문제 |
| [모드 붕괴](#gan-mode-collapse) | G가 소수 출력만 반복 |

## 더 읽을거리
- [Generative Adversarial Nets (arXiv 1406.2661)](https://arxiv.org/abs/1406.2661) — 식 1, 비포화 대안, Algorithm 1(본문 직접 읽음).
