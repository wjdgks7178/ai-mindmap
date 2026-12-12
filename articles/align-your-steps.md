# Align Your Steps (AYS)

> Align Your Steps(Sabour·Fidler·Kreis, 2024)는 **확산 모델 샘플링에서 "어느 노이즈 수준을 방문할지"의 스케줄을 확률 미적분학 기법으로 최적화해, 적은 단계에서도 품질을 높이는 방법**이다.

## 쉽게 말하면
산을 10걸음으로 내려와야 한다면 **어디에 발을 디딜지**가 결과를 좌우한다. 평평한 곳은 크게 건너뛰고 가파르고 위험한 곳은 촘촘히 디디도록 **발자국 위치를 미리 계산**해 두는 것이다.

## 자세히
(arXiv 2404.14507 초록 직접 읽음, 2026-12-12. KL 상한 같은 세부는 초록에 없다.)
- **문제**: 확산 모델 샘플링은 순차적 네트워크 평가가 많아 느리다. 기존 연구는 주로 **더 빠른 해법기**([ODE 해법기](#ode-solvers-for-diffusion))에 집중했고, **스케줄은 손으로 설계**했다.
- **접근**: 샘플링을 **이산 노이즈 수준 집합(샘플링 스케줄)** 위의 미분방정식 풀이로 보고, **확률 미적분학**으로 스케줄을 **특정 해법기·학습된 모델·데이터셋**에 맞춰 최적화한다.
- **결과(저자)**: 이미지·비디오·2D 장난감 데이터와 여러 샘플러에서 **거의 모든 실험에서 손으로 만든 스케줄을 능가**, 특히 **적은 단계**에서 "샘플링 스케줄 최적화의 미개척 잠재력"을 보인다고 주장.
- **중요한 제한**: 스케줄은 **해법기·모델·데이터셋마다 특정**되며 범용이 아니다.
- **실사용**: Diffusers에서 SDXL용 10단계 AYS 타임스텝 `[999, 845, 730, 587, 443, 310, 193, 116, 53, 13]`을 제공해 `timesteps=`로 넘길 수 있다([스케줄러 타임스텝](#scheduler-timesteps) 문서 기준).

## 그림으로 보기
```mermaid
flowchart LR
  A["균등 스케줄: 10단계"] --> Q1["품질 보통"]
  B["AYS 스케줄: 10단계(최적화)"] --> Q2["품질 높음"]
```
```mermaid
flowchart TD
  S["솔버+모델+데이터셋"] --> O["스케줄 최적화(확률 미적분)"]
  O --> T["맞춤 타임스텝"]
```

## 예시
```python
from diffusers.schedulers import AysSchedules
sched = AysSchedules["StableDiffusionXLTimesteps"]  # 10단계
image = pipeline(prompt, timesteps=sched).images[0]
```
빠른 초안 생성에서 25단계 선형과 비슷한 품질을 10단계로 얻는 용도.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| AYS | 방문할 노이즈 수준(스케줄) 최적화 |
| [ODE 해법기](#ode-solvers-for-diffusion) | 한 단계를 풀어 가는 수치 방법 |
| [Karras 시그마](#karras-sigmas) | 시그마를 중간에 촘촘히 두는 설계 |
| [증류](#progressive-distillation) | 모델을 재학습해 단계 축소 |

## 더 읽을거리
- [Align Your Steps (arXiv 2404.14507)](https://arxiv.org/abs/2404.14507) — 샘플링 스케줄 최적화, 초록 직접 읽음.
- [Schedulers — Diffusers 문서](https://huggingface.co/docs/diffusers/using-diffusers/schedulers) — AYS 사용 예, 직접 읽음.
