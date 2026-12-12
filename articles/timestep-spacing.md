# 타임스텝 간격 (Timestep Spacing)

> 타임스텝 간격은 **학습 때의 전체 타임스텝(예: 0~999) 중 샘플링에서 실제로 방문할 단계를 어떻게 뽑을지**(leading·linspace·trailing) 정하는 설정이다. 잘못 잡으면 학습과 추론이 어긋나 밝기·품질 문제가 생긴다.

## 쉽게 말하면
1,000칸짜리 계단에서 10칸만 밟고 내려간다면 **맨 꼭대기 칸을 밟고 시작하는지** 같은 선택이 중요하다. 꼭대기를 빼먹으면 "순수 노이즈"에서 출발한다는 모델의 기대와 어긋나 이상한 결과가 나온다.

## 자세히
(Diffusers "Schedulers" 문서와 arXiv 2305.08891 초록 직접 읽음, 2026-12-12.)
- **세 가지 간격(문서)**:
  | 전략 | 방식 | 예 |
  |---|---|---|
  | `leading` | 균등한 간격 | `[900, 800, …, 100, 0]` |
  | `linspace` | 처음과 끝을 포함해 균등 분할 | `[1000, 888.89, …, 0]` |
  | `trailing` | **마지막 단계를 포함**하고 끝에서부터 균등 분할 | `[999, 899, …, 99]` |
- **trailing의 이점**: 문서는 적은 단계(예: 5단계)에서 **더 세부 있는 품질**을 내는 경향이 있다고 한다(표준 단계 수에서는 차이가 덜 뚜렷).
- **이론적 근거(논문)**: 흔한 노이즈 스케줄은 **마지막 타임스텝의 SNR이 0이 아니고**, 일부 샘플러는 **마지막 타임스텝에서 시작하지 않는다**. 추론 때 모델은 실제로 순수 가우시안 노이즈를 받아 **학습-추론 불일치**가 생겨 Stable Diffusion이 **중간 밝기 쪽으로 편향**되고 매우 밝거나 어두운 이미지를 만들기 어렵다. 해법 네 가지: ① 터미널 SNR 0으로 스케줄 재조정 ② **v-prediction** 학습 ③ **항상 마지막 타임스텝에서 시작**(= trailing) ④ CFG 재조정으로 과노출 방지.
- 설정은 [스케줄러](#scheduler-timesteps)의 `timestep_spacing` 인자에서 한다.

## 그림으로 보기
```mermaid
flowchart LR
  T["학습 타임스텝 0~999"] --> L["leading: 시작을 건너뜀"]
  T --> LS["linspace: 양끝 포함"]
  T --> TR["trailing: 마지막 단계에서 시작"]
```
```mermaid
flowchart TD
  X["마지막 단계 SNR ≠ 0 + 시작 단계 누락"] --> M["학습·추론 불일치"]
  M --> B["밝기 편향"]
  F["제로 SNR + trailing"] --> OK["일치"]
```

## 예시
```python
pipe.scheduler = DPMSolverMultistepScheduler.from_config(
    pipe.scheduler.config, timestep_spacing="trailing")
```
5~10단계의 빠른 생성에서 `trailing`을 켜 세부가 달라지는지 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 타임스텝 간격 | 어느 단계를 방문할지의 뽑기 규칙 |
| 노이즈 스케줄 | 각 단계의 노이즈 크기 곡선 |
| [Align Your Steps](#align-your-steps) | 방문 단계를 최적화한 스케줄 |
| 샘플링 단계 수 | 방문하는 단계의 개수 |

## 더 읽을거리
- [Common Diffusion Noise Schedules and Sample Steps are Flawed (arXiv 2305.08891)](https://arxiv.org/abs/2305.08891) — 제로 SNR과 시작 단계 문제, 초록 직접 읽음.
- [Schedulers — Diffusers 문서](https://huggingface.co/docs/diffusers/using-diffusers/schedulers) — spacing 표, 직접 읽음.
