# StepLR 스케줄러

> StepLR은 **정해진 에폭(step_size)마다 학습률에 일정한 비율(gamma)을 곱해 줄이는** 가장 단순한 학습률 스케줄러다. 초반엔 큰 걸음으로 빨리 가고, 뒤로 갈수록 작은 걸음으로 세밀하게 맞춘다.

## 쉽게 말하면
길을 찾을 때 처음에는 성큼성큼 걷다가, 목적지 근처에서는 한 발씩 조심해서 걷는 것과 같다. StepLR은 "7걸음마다 걸음 폭을 10분의 1로 줄이기" 같은 규칙을 자동으로 적용한다.

## 자세히
(PyTorch 문서 `torch.optim.lr_scheduler.StepLR`(2.9 문서 페이지)과 전이학습 튜토리얼을 2026-12-14에 읽었다.)
- **인자(문서)**: `optimizer`(조절 대상), `step_size`(몇 에폭마다 줄일지), `gamma`(곱할 비율, 기본 0.1), `last_epoch`(기본 -1, 이때 초기 학습률을 설정).
- **동작(문서)**: `step_size` 에폭마다 각 파라미터 그룹의 학습률에 `gamma`를 곱한다. 다른 코드가 학습률을 바꿔도 함께 적용될 수 있다.
- **문서의 예**: 초기 학습률 0.05, `step_size=30`, `gamma=0.1` → 에폭 0~29는 0.05, 30~59는 0.005, 60~89는 0.0005. 이후도 30에폭마다 1/10.
- **전이학습 튜토리얼의 사용**: `StepLR(optimizer, step_size=7, gamma=0.1)`로 7에폭마다 학습률을 10배 줄였고 SGD 학습률 0.001, 25에폭을 썼다.
- **호출 위치**: 문서 예제는 에폭 루프의 끝(학습·검증 뒤)에 `scheduler.step()`을 한 번 부른다. 한 에폭 안에서의 옵티마이저 갱신 순서에 대한 명시적 설명은 이 문서 페이지에는 없었다(일반적으로 `optimizer.step()` 뒤에 `scheduler.step()`).
- **장단점(해석)**: 단순하고 예측 가능하지만 감소 시점을 사람이 정해야 한다. 부드럽게 줄이는 코사인 스케줄이나 검증 손실이 정체하면 줄이는 `ReduceLROnPlateau`가 대안이다.
- **LLM 학습에서는**: 보통 워밍업 후 코사인 감쇠를 많이 쓰지만 이 지도에서 문서로 직접 확인하지는 않았다.

## 그림으로 보기
```mermaid
flowchart LR
  A["에폭 0~29<br/>lr 0.05"] --> B["에폭 30~59<br/>lr 0.005"] --> C["에폭 60~89<br/>lr 0.0005"]
```
```mermaid
flowchart TD
  L["에폭 루프"] --> T["학습·검증"] --> S["scheduler.step()"] --> C{"step_size 도달?"}
  C -- "예" --> D["lr ← lr × gamma"]
  C -- "아니오" --> L
```

## 예시
```python
opt = torch.optim.SGD(model.parameters(), lr=0.05, momentum=0.9)
sched = torch.optim.lr_scheduler.StepLR(opt, step_size=30, gamma=0.1)
for epoch in range(90):
    train(...); validate(...)
    sched.step()
```
- 교육 소재: 학습률을 그래프로 그려 "계단 모양 감소"를 눈으로 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| StepLR | 일정 간격으로 계단식 감소 |
| ReduceLROnPlateau | 검증 지표 정체 시 감소 |
| 코사인 감쇠 | 부드러운 곡선 감소 |
| [학습률](#learning-rate) | 스케줄러가 조절하는 값 |

## 더 읽을거리
- [StepLR (PyTorch 문서)](https://docs.pytorch.org/docs/2.9/generated/torch.optim.lr_scheduler.StepLR.html) — 인자와 예(직접 읽음).
- [Transfer Learning Tutorial (PyTorch)](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html) — step_size=7, gamma=0.1 사용(직접 읽음).
