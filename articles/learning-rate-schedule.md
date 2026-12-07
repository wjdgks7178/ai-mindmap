# 학습률 스케줄

> 학습 중 학습률을 고정하지 않고 시간에 따라 바꾸는 방법. 처음엔 작게 올리고(워밍업) 점점 줄여(감쇠) 초반 안정성과 후반 정밀도를 함께 얻는다.

## 쉽게 말하면
산을 내려가 가장 낮은 지점을 찾는 상황이다. 처음에는 큰 걸음으로 빨리 내려가고, 바닥 근처에서는 작은 걸음으로 조심해야 제자리에서 맴돌지 않는다. 걸음 크기를 시간에 따라 줄이는 규칙이 스케줄이다.

## 자세히
(PyTorch 2.15 `torch.optim` 문서의 lr_scheduler 절을 읽고 정리, 수치는 직접 계산)
- **PyTorch 스케줄러 목록(문서)**: 단계 감쇠 `StepLR`·`MultiStepLR`, 지수·다항 `ExponentialLR`·`PolynomialLR`, 코사인 `CosineAnnealingLR`·`CosineAnnealingWarmRestarts`, 주기형 `CyclicLR`·`OneCycleLR`, 선형·상수 `LinearLR`·`ConstantLR`, 지표 기반 `ReduceLROnPlateau`, 조합용 `SequentialLR`·`ChainedScheduler`.
- **워밍업**: 문서에 별도 워밍업 스케줄러는 없고 `LinearLR`로 올린 뒤 `SequentialLR`로 이어 붙이는 식으로 구성한다(문서 해석).
- **호출 순서**: 배치마다 `optimizer.step()`, 에폭 끝에 `scheduler.step()`. 1.1.0 이전에는 순서가 반대였고, 잘못 부르면 스케줄 첫 값을 건너뛴다.
- **직접 계산(워밍업 100스텝 + 코사인 감쇠, 최대 1e-3, 총 1000스텝)**: 스텝 0은 1.0e-5, 50은 5.1e-4, 99는 1.0e-3. 감쇠 구간에서 300스텝은 8.8e-4, 550은 5.0e-4, 900은 3.0e-5, 999는 3.1e-9. 단계 감쇠(300스텝마다 ×0.1)는 1e-3 → 1e-4 → 1e-5 → 1e-6.
- **장난감 실험**(잡음 낀 기울기로 w²를 최소화, 1000스텝, 200회 평균): 학습률 0.05 고정은 최종 |w| 평균 0.262, 같은 최대값에서 코사인으로 0까지 줄이면 0.074로 약 3.5배 정확했다. 잡음이 있는 최적화에서 끝에 학습률을 줄이는 효과를 보여 주는 단순 실험일 뿐 대형 모델의 결과가 아니다.
- **LLM 학습의 흔한 조합(일반 지식)**: 워밍업 후 코사인 감쇠가 널리 쓰인다. 구체 값은 모델마다 다르다.

## 그림으로 보기
```mermaid
flowchart LR
    W["워밍업: 0에서 최대로 상승"] --> P["최대 학습률 근처"] --> D["코사인으로 0 근처까지 감쇠"]
```

```mermaid
flowchart TB
    S["스케줄 종류"] --> A["단계 감쇠 StepLR"]
    S --> B["코사인 CosineAnnealingLR"]
    S --> C["주기 OneCycleLR"]
    S --> D["지표 기반 ReduceLROnPlateau"]
```

## 예시
```python
opt = torch.optim.AdamW(model.parameters(), lr=1e-3)
sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=1000)
for batch in loader:
    loss.backward(); opt.step(); sched.step(); opt.zero_grad()
```
(위 코드는 배치마다 스케줄을 진행하는 예. 문서 예제는 에폭 단위로 부른다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [학습률의 영향](#learning-rate-effect) | 값 하나의 크기 효과. 스케줄은 그 값을 시간에 따라 바꾸는 것 |
| 옵티마이저 | 방향과 크기 계산. 스케줄러는 학습률만 조절 |
| 적응형 학습률(Adam) | 파라미터별 자동 조정. 스케줄과 함께 쓰는 경우가 많다 |

## 더 읽을거리
- [PyTorch: torch.optim (2.15)](https://docs.pytorch.org/docs/2.15/optim.html) — lr_scheduler 종류와 호출 순서
