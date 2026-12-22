# 합성 데이터로 사전학습 (KernelSynth)

> 실제 시계열이 부족해 **가우시안 프로세스로 합성한 시계열**을 공개 데이터에 섞어 사전학습하는 방법. Chronos는 이 합성 데이터가 일반화를 높인다고 보고했다.

## 쉽게 말하면
수영 선수 훈련에 실제 대회 영상만으로 부족하니, 다양한 파도 조건을 만드는 수조 시뮬레이터를 추가하는 것과 같다. 현실에 없던 패턴도 연습해 처음 보는 바다에서도 덜 당황한다.

## 자세히
(Chronos 논문 초록, arXiv 2403.07815 기준)
- 학습 코퍼스 = **공개 시계열 데이터셋 + 가우시안 프로세스로 만든 합성 데이터**. 합성 데이터는 일반화 성능을 높이려는 목적이다.
- **KernelSynth(논문 본문 확인)**: 선형·RBF·주기 커널 은행에서 커널 몇 개를 뽑아 +·×로 무작위 합성하고, 그 커널의 평균 0 GP에서 시계열을 뽑는다. 약 100만 개 생성([GP 커널](#gaussian-process-kernels)).
- **혼합 비율**: 학습 땐 TSMixup 증강과 KernelSynth를 9:1로 섞었고, 합성 약 10%에서 가장 일관되게 좋았다([합성 데이터 비율](#synthetic-data-ratio), [TSMixup](#tsmixup)).
- **결과**: 학습 코퍼스에 있는 데이터셋에서는 다른 방법을 크게 앞서고, 새 데이터셋에서는 그 데이터로 따로 학습한 방법과 비슷하거나 가끔 더 낫다. 평가는 42개 데이터셋.
- **의미**: 시계열은 텍스트처럼 방대한 공개 코퍼스가 없어 합성 데이터가 파운데이션 모델의 보충 수단이 된다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    R["공개 시계열 데이터"] --> C["사전학습 코퍼스"]
    G["GP 커널 조합 합성"] --> C
    C --> M["Chronos 학습"]
```
```mermaid
flowchart TD
    K1["추세 커널"] --> S["커널 조합"]
    K2["주기 커널"] --> S
    K3["잡음 커널"] --> S
    S --> X["합성 시계열 샘플"]
```

## 예시
```python
from sklearn.gaussian_process.kernels import RBF, ExpSineSquared, WhiteKernel
import numpy as np
k = RBF(10) + ExpSineSquared(1.0, 7.0) + WhiteKernel(0.1)
y = np.random.multivariate_normal(np.zeros(100), k(np.arange(100)[:,None]))
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 합성 데이터 사전학습 | 가짜 데이터로 일반화 보강 |
| 데이터 증강 | 기존 샘플을 변형 |
| [제로샷 예측](#zero-shot-forecasting-chronos) | 재학습 없이 새 데이터에 적용 |

## 더 읽을거리
- [Chronos (arXiv 2403.07815)](https://arxiv.org/abs/2403.07815) — 합성 데이터와 평가.
