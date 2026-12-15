# RL의 샘플러-학습기 수치 일치

> LLM 강화학습에서 답을 생성하는 **샘플러(vLLM 등 추론 엔진)**와 기울기를 계산하는 **학습기(FSDP 등)**가 같은 가중치인데도 토큰 확률을 조금씩 다르게 계산하면, 의도한 on-policy 학습이 몰래 off-policy가 되어 학습이 불안정해진다.

## 쉽게 말하면
학생(모델)이 시험을 치르고(샘플링), 선생님이 채점해 학습시킨다(학습). 그런데 시험장 계산기와 채점실 계산기가 소수점 아래에서 다르다면, 선생님은 "이 학생이 이 답을 낼 확률"을 잘못 알고 엉뚱한 방향으로 가르치게 된다.

## 자세히
- **구조**: 하이브리드 RL 시스템은 롤아웃(생성)을 빠른 추론 엔진으로, 학습을 별도 백엔드로 한다. 가중치가 같아도 커널·정밀도·합산 순서가 달라 토큰 확률이 어긋난다. Yao 등의 논문은 일부 토큰에서 두 엔진의 확률이 크게 모순되어 on-policy가 off-policy로 바뀐다고 보고한다.
- **원인**(검색 결과 종합): 서로 다른 커널과 정밀도, MoE 모델의 전문가 라우팅 불일치, [BF16](#fp16-bf16-precision) 반올림 오차가 자기회귀 디코딩 중 누적되는 것. 한 논문은 FP16이 불일치를 크게 줄인다고 주장한다(arXiv 2510.26788).
- **교정법**:
  - **TIS(Truncated Importance Sampling)**: 학습기/샘플러 확률비로 기울기를 재가중하되 극단값을 잘라낸다.
  - **MIS(Masked IS)**: 가중치가 너무 큰 샘플을 거부한다(시퀀스 수준 적용 변형도 있음).
  - **정렬**: vLLM RFC는 라우팅 재생(R3)과 lm_head를 fp32로 맞추는 제안을 담았다.
  - **배치 불변 커널**: Thinking Machines 글에서 Qwen3 실험에서 샘플러·학습기 로그확률의 KL이 중요도 가중 시 약 0.001, 가중 없이는 KL이 치솟고 약 318 스텝 근처에서 보상이 붕괴했으며, 비트 단위로 일치하는 커널을 쓰면 KL이 0이었다고 한다([배치 불변 커널](#batch-invariant-kernels)).
- **한계**: 어느 교정이 최선인지 합의는 없고, 배치 불변은 전체 일치의 한 요소일 뿐이라고 vLLM RFC가 강조한다.
- **진단**: 롤아웃 엔진이 기록한 토큰별 로그확률과 학습 엔진이 같은 토큰을 다시 평가한 값을 비교해 어긋남을 잰다(arXiv 2605.14220).

## 그림으로 보기
```mermaid
flowchart LR
  W["같은 가중치"] --> S["샘플러 vLLM<br/>토큰 확률 p_s"]
  W --> T["학습기 FSDP<br/>토큰 확률 p_t"]
  S --> G["p_s ≠ p_t"]
  T --> G
  G --> O["off-policy 편향"]
  O --> C["불안정·보상 붕괴"]
```
```mermaid
flowchart TD
  P["불일치 문제"] --> A["재가중: TIS·MIS"]
  P --> B["수치 정렬: FP16·fp32 lm_head·라우팅 재생"]
  P --> C["결정적 커널: 배치 불변"]
```

## 예시
- GRPO로 수학 추론 모델을 학습하다 보상이 갑자기 꺼지면, 로그확률 KL(샘플러 vs 학습기) 곡선을 먼저 확인한다.
- 학습 코드에 `rollout_logprobs`를 함께 저장해 학습기 로그확률과의 비를 구하고 상한(예: 2)으로 잘라 가중치에 곱한다(TIS의 간단한 형태).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| on-policy | 현재 정책이 만든 데이터로 학습 |
| off-policy | 다른(옛) 정책 데이터로 학습, 보정 필요 |
| [중요도 샘플링](#importance-sampling) | 확률비로 분포 차이를 보정하는 일반 기법 |
| [GRPO](#grpo) | 이 문제가 나타나는 대표적 RL 알고리즘 |

## 더 읽을거리
- [On the Rollout-Training Mismatch in Modern RL Systems](https://openreview.net/pdf/325f91538e61ba160793adc5029888c00d06fa7a.pdf) — TIS 제안.
- [Defeating the Training-Inference Mismatch via FP16](https://arxiv.org/pdf/2510.26788) — FP16 주장.
- [vLLM RFC: Training-Inference Consistency for RL](https://github.com/vllm-project/vllm/issues/48305) — 정렬 과제 정리.
- [Defeating Nondeterminism in LLM Inference](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) — KL·보상 붕괴 사례.
