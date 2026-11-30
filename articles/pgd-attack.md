# PGD 공격

> Projected Gradient Descent. 입력을 손실이 커지는 방향으로 **여러 걸음 반복해서** 움직이고, 매 걸음 뒤에 "허용 범위(ε-공)" 안으로 되돌려 놓는 적대적 공격이다. FGSM의 한 걸음 공격을 반복·확장한 것으로, Madry 외(2017)가 "1차 정보만 쓰는 가장 강한 공격"으로 제안하고 적대적 학습의 기준 공격이 됐다.

## 쉽게 말하면
FGSM이 눈 감고 한 걸음 내딛는 것이라면 PGD는 한 걸음마다 방향을 다시 확인하며 산을 오르는 것이다. 단, "원래 사진에서 ε 이상 벗어나면 안 된다"는 울타리가 있어서 울타리 밖으로 나가면 다시 울타리 안으로 끌어다 놓는다. 시작 위치도 울타리 안의 무작위 지점에서 출발해 여러 번 시도할 수 있다.

## 자세히
Madry 외, *Towards Deep Learning Models Resistant to Adversarial Attacks*(arXiv 1706.06083) PDF를 직접 읽었다.
- **형태**: 한 걸음 선형화 공격(FGSM)이 내부 최대화 문제를 푸는 간단한 방법이라면, 그 다중 걸음 변형이 PGD다. 매 반복에서 기울기 방향(∞-노름이면 부호)으로 이동하고 ε-공으로 **투영(projection)** 한다. 시작은 **자연 예시 주변의 균일 무작위 지점**.
- **논문의 설정**
  - MNIST: **40번 반복**, 걸음 크기 **0.01**, ε=**0.3**.
  - CIFAR10: ε=**8**(0~255 스케일), **7걸음, 걸음 크기 2**. 가장 센 평가 공격은 20걸음.
  - 훈련 중에는 여러 에폭에 걸쳐 같은 예시를 다시 만나므로 배치마다 재시작할 필요가 없다고 설명한다.
- **왜 "범용 1차 공격"이라 하나**: 무작위 시작 20번의 최종 손실 값이 서로 가깝게 몰리고(최대 105번 재시작에서도 극단값 없음), 지역 최대점이 많아도 손실 값은 비슷했다. 그래서 PGD에 견고하게 학습하면 다른 1차 공격에도 견고할 것이라는 가설을 세운다. 단 "고립된 더 나쁜 점이 없다"는 보장은 아니라고 한다(주장·경험적 관찰).
- **FGSM 학습의 한계**: 논문은 FGSM으로만 훈련하면 조금 더 정교한 공격에 뚫린다고 지적한다. CIFAR10 표에서 읽은 값: 표준 훈련 네트워크(Simple/Wide)는 자연 정확도 92.7%/95.2%이고 FGSM 공격에 27.5%/32.7%, PGD 공격에는 0.8%/3.5%로 떨어졌다(표 해독이 거칠어 대략적 값).
- **평가 공격 모음**: PGD(반복·재시작 수 변경), Carlini-Wagner 손실 PGD(CW, 확신도 κ=50은 CW+), 블랙박스 전이 공격(독립 학습 복사본 A', 자연 학습 모델 A_nat, 다른 구조 B).
- **교훈(제안)**: 방어를 평가할 때 FGSM만 쓰면 과대평가된다. 최소한 무작위 시작 PGD, 여러 번 재시작, 다른 손실(CW) 공격까지 돌려야 한다. 이후 연구에서 PGD도 뚫는 방법이 나올 수 있으므로 "PGD 견고성 = 완전한 견고성"은 아니다.
- **적대적 학습과 연결**: 내부 최대화를 PGD로 풀고 외부 최소화를 일반 학습으로 푸는 min-max 구조가 PGD 적대적 학습이다([적대적 학습](#adversarial-training)).

## 그림으로 보기
```mermaid
flowchart TD
  S["시작: 원본 + 무작위 잡음(ε 안)"] --> G["기울기 계산"]
  G --> U["부호 방향으로 한 걸음"]
  U --> P["ε-공 안으로 투영"]
  P --> Q{"반복 횟수 도달?"}
  Q -->|"아니오"| G
  Q -->|"예"| A["적대적 사례 완성"]
```
```mermaid
flowchart LR
  F["FGSM: 한 걸음"] --> M["PGD: 여러 걸음 + 투영 + 무작위 시작"]
  M --> T["적대적 학습의 기준 공격"]
```

## 예시
```python
# 개념 코드: L∞ PGD (PyTorch 스타일)
def pgd(model, x, y, eps=0.3, alpha=0.01, steps=40):
    x_adv = x + torch.empty_like(x).uniform_(-eps, eps)
    x_adv = x_adv.clamp(0, 1)
    for _ in range(steps):
        x_adv.requires_grad_(True)
        loss = F.cross_entropy(model(x_adv), y)
        grad, = torch.autograd.grad(loss, x_adv)
        x_adv = x_adv.detach() + alpha * grad.sign()
        x_adv = torch.min(torch.max(x_adv, x - eps), x + eps).clamp(0, 1)
    return x_adv
```
- 교육 활용: MNIST에서 ε=0.3, 40걸음 PGD의 정확도와 FGSM 정확도를 비교해 "한 걸음 vs 여러 걸음"의 차이를 체험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [FGSM](#fgsm) | 한 걸음, 빠르지만 약함 |
| PGD | 여러 걸음 + 투영 + 무작위 시작, 더 강함 |
| BIM/I-FGSM | 무작위 시작 없이 반복하는 변형(PGD와 비슷하나 시작이 다름) |
| CW 공격 | 정답·오답 로짓 차이를 직접 최적화하는 다른 손실 |

## 더 읽을거리
- [Towards Deep Learning Models Resistant to Adversarial Attacks (arXiv 1706.06083)](https://arxiv.org/abs/1706.06083) — PGD와 적대적 학습, 설정값(PDF 직접 읽음).
