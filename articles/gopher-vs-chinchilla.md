# Gopher vs Chinchilla

> Gopher(2,800억 파라미터)와 Chinchilla(700억 파라미터)는 **같은 연산 예산으로 "큰 모델을 적게 학습"할지 "작은 모델을 많이 학습"할지를 직접 비교한 DeepMind의 실험**이다. 결과는 작은 모델을 4배 많은 데이터로 학습한 Chinchilla의 승리였다.

## 쉽게 말하면
같은 시간(연산)을 주고 한 학생은 두꺼운 참고서 1권을 대충 훑고, 다른 학생은 얇은 참고서를 4번 정독했다. 시험은 **얇은 책을 정독한 학생**이 더 잘 봤다. 모델 크기만 키우는 경쟁이 최선이 아니었다.

## 자세히
(arXiv 2203.15556 "Training Compute-Optimal Large Language Models" 초록 직접 읽음, 2026-12-12.)
- **질문**: 고정된 연산 예산에서 최적의 모델 크기와 학습 토큰 수는?
- **핵심 발견**: 기존 대형 언어모델은 **"크게 과소학습(undertrained)"** 되어 있었다. 모델 크기와 토큰 수가 **함께** 커져야 하며, 파라미터가 2배면 토큰도 2배.
- **실험**: Gopher(2,800억)와 **같은 연산 예산**으로 **700억 파라미터** Chinchilla를 **약 4배 많은 데이터**로 학습.
- **결과**: Chinchilla가 Gopher·GPT-3·Jurassic-1·Megatron-Turing NLG를 여러 downstream 과제에서 앞섰다. **MMLU 평균 정확도 67.5%로 Gopher보다 7%p 이상** 높았다. 초록은 토큰 수 자체(1.4T)는 적지 않는다.
- **실용 이점**: 모델이 작아 **미세조정·추론 연산이 적다**. [컴퓨트 최적 학습](#compute-optimal-training)의 근거가 된 대표 논문이다.
- 이후 흐름(일반): 추론 비용까지 고려해 최적보다 더 오래 학습하는 [과잉 학습 소형 모델](#overtraining-small-models) 경향이 나왔다.

## 그림으로 보기
```mermaid
flowchart LR
  B["같은 연산 예산"] --> G["Gopher: 2,800억 파라미터, 데이터 적음"]
  B --> C["Chinchilla: 700억 파라미터, 데이터 약 4배"]
  C --> R["MMLU 67.5%: Gopher보다 7%p 이상 높음"]
```
```mermaid
flowchart TD
  U["과소학습된 대형 모델"] --> S["모델 크기와 토큰을 함께 키움"]
  S --> O["컴퓨트 최적"]
```

## 예시
- 비용 관점: 같은 성능이면 작은 모델이 서비스(추론) 비용이 낮다.
- 사내 모델을 직접 학습한다면 파라미터를 키우기 전에 **데이터 양이 충분한지**부터 점검한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Chinchilla | 연산 최적 비율의 실증 |
| [과잉 학습 소형 모델](#overtraining-small-models) | 추론 비용을 위해 최적보다 더 오래 학습 |
| 스케일링 법칙(Kaplan) | 모델 크기를 더 중시했던 이전 결론 |

## 더 읽을거리
- [Training Compute-Optimal Large Language Models (arXiv 2203.15556)](https://arxiv.org/abs/2203.15556) — Chinchilla 결과, 초록 직접 읽음.
