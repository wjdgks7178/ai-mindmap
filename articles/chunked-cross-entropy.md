# 청크 교차 엔트로피

> 교차 엔트로피 손실을 계산할 때 **전체 어휘에 대한 로짓 행렬을 한 번에 만들지 않고 조각(청크)별로 계산·합산**해 GPU 메모리를 줄이는 방법. 어휘가 커진 최신 LLM에서 손실층이 메모리의 큰 비중을 차지하기 때문에 중요하다.

## 쉽게 말하면
도서관의 모든 책(어휘) 중 정답 책의 인기 순위를 알려면 모든 책의 점수표를 한 장에 다 펼칠 필요가 없다. 서가를 한 칸씩 보며 "지금까지의 합계"만 갱신하면 된다. 큰 표를 펼치는 대신 **한 칸씩 합계만 갱신**하는 방식이다.

## 자세히
- **문제**: 손실은 토큰 N개 × 어휘 V개의 로짓 행렬이 필요하다. V=128,256, N=32,768(bf16)이면 약 7.8 GiB(직접 계산). Apple 논문 *Cut Your Losses in Large-Vocabulary Language Models*(arXiv 2411.09009, 초록 직접 읽음)은 어휘가 커질수록 이 층이 학습 메모리에서 불균형하게 큰 몫을 차지하고, 작은 모델에서는 나머지 전체보다 클 수도 있다고 한다.
- **핵심 수식**: 손실 = −(정답 로짓) + logsumexp(전체 로짓). logsumexp는 청크별로 나눠 **안정적으로 합칠 수 있다**: 청크마다 최댓값 m을 빼고 지수합을 구해 누적 최댓값 기준으로 다시 맞춘다(직접 파이썬으로 1,000개 로짓을 100개씩 10청크로 계산해 전체 계산과 소수 15자리까지 같은 값 확인).
- **구현 계열**: ① 청크로 나눠 계산하고 역전파 때 다시 계산(Liger의 FusedLinearCrossEntropy, [Liger Kernel](#liger-kernel)) ② Cut Cross-Entropy(CCE): 전체 로짓 행렬을 전역 메모리에 만들지 않고 정답 토큰 로짓만 뽑고 logsumexp를 즉석에서 계산하는 커널. 논문 주장: Gemma 2 2B에서 손실 계산 메모리 **24 GB → 약 1 MB**, 분류기 헤드 총 메모리 **28 GB → 약 1 GB**, 속도·수렴 손해 없음. 수치 정밀도 아래의 기울기 계산도 건너뛴다.
- **대가**: 구현 복잡도, 커널 의존성, 역전파 재계산 비용. 어휘가 작거나 배치가 작으면 이득이 작다(해석).
- 관련: 로짓에 상한을 거는 [로짓 소프트캡핑](#logit-softcapping)과는 별개 기법.

## 그림으로 보기
```mermaid
flowchart LR
    A["N×V 로짓 전체 생성"] --> B["logsumexp 한 번"] --> C["손실"]
    X["청크 1 → 청크 2 → … 누적 max·합"] --> Y["같은 손실, 메모리 작음"]
```
```mermaid
flowchart TD
    H["은닉 상태"] --> K["청크로 분할"]
    K --> L["청크별 로짓 계산"]
    L --> M["running max·지수합 갱신"]
    M --> L
    M --> R["logsumexp 완성"]
    R --> S["손실 = logsumexp − 정답 로짓"]
```

## 예시
- 컨텍스트를 4K→16K로 늘려 파인튜닝하다 손실 계산에서 OOM이 날 때, 융합/청크 손실 옵션으로 로짓 임시 텐서를 없애면 같은 GPU에서 가능해진다.
- 학습 프레임워크(TRL·Axolotl 등)의 Liger 통합 옵션으로 켠다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [Liger Kernel](#liger-kernel) | 청크/융합 손실을 포함한 라이브러리 |
| [교차 엔트로피](#cross-entropy) | 손실 정의 자체 |
| [logsumexp 안정화](#logsumexp-cross-entropy-fused) | 청크 합산의 수학적 근거 |
| [그래디언트 체크포인팅](#gradient-checkpointing) | 활성값을 다시 계산해 메모리 절약. 목적이 비슷한 다른 기법 |

## 더 읽을거리
- [Cut Your Losses in Large-Vocabulary Language Models (arXiv 2411.09009)](https://arxiv.org/abs/2411.09009) — CCE 초록·수치(직접 읽음).
- [linkedin/Liger-Kernel](https://github.com/linkedin/Liger-Kernel) — FusedLinearCrossEntropy(직접 읽음).
