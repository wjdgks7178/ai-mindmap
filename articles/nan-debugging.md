# 학습 중 nan 디버깅

> 손실이나 기울기가 **NaN(숫자 아님)·inf**로 변하면 학습이 망가진다. 원인을 좁히는 순서: 정밀도(fp16) → 학습률 → 데이터 → 수식(0으로 나누기·log 0)이다.

## 쉽게 말하면
계산기에서 0으로 나누면 "오류"가 뜨고 그 뒤의 모든 계산이 오류로 번진다. NaN도 한 번 생기면 가중치 전체로 번져 버린다. 어디서 처음 생겼는지 거슬러 찾아야 한다.

## 자세히
(PyTorch autograd·AMP 문서 2.15, 2026-12-16 확인.)
- **이상 탐지 켜기**: `torch.autograd.detect_anomaly(check_nan=True)` 또는 `set_detect_anomaly(True)`. 켜면 역전파에서 **NaN이 생기는 연산에서 오류**를 내고, 그 연산을 만든 **순전파 호출의 traceback**을 보여 준다. 문서 경고: **디버깅 전용**이며 실행이 느려진다.
- **fp16 문제**: 작은 fp16 기울기가 0으로 언더플로할 수 있어 `GradScaler`가 손실을 키워 기울기 크기를 유지하고, 옵티마이저 갱신 전에 **언스케일**한다. bf16 사전학습 모델은 fp16 범위에서 **오버플로**할 수 있어 스케일 계수가 1 아래로 내려갈 수 있다 → AMP/fp16에서 손실·기울기에 NaN이 보이면 **모델이 fp16과 호환되는지 확인**(문서 지침). bf16 예제는 `GradScaler` 없이 `autocast`만 쓴다.
- **autocast 주의**: `softmax`, `log_softmax`, `layer_norm`, `cross_entropy`, `nll_loss`, `mse_loss` 등은 CUDA에서 fp32로 수행된다. `binary_cross_entropy`는 autocast 영역에서 오류 → `BCEWithLogitsLoss`를 쓴다.
- 점검 순서(일반 경험칙): ① bf16로 바꿔 보기, ② 학습률 낮추기·[워밍업](#learning-rate-warmup) 추가, ③ 입력 데이터에 NaN·극단값이 없는지 검사, ④ `log(0)`·`0으로 나누기`·`sqrt(음수)` 확인, ⑤ 기울기 클리핑(문서 해당 페이지에는 설명 없음), ⑥ 마지막으로 정상이던 체크포인트에서 재시작.

## 그림으로 보기
```mermaid
flowchart TD
  N["NaN 발생"] --> A["detect_anomaly 켜기"]
  A --> B{"fp16?"}
  B -->|"예"| C["bf16 시도·GradScaler·모델 호환 확인"]
  B -->|"아니오"| D["학습률·데이터·log0 점검"]
```

## 예시
```python
import torch
with torch.autograd.detect_anomaly():
    loss = model(x).sum()
    loss.backward()    # NaN을 만든 순전파 연산의 traceback 출력
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NaN | 정의되지 않은 값 |
| inf | 표현 범위를 넘음 |
| 기울기 소실 | 값이 0에 가까워짐(NaN 아님) |

## 더 읽을거리
- [PyTorch autograd](https://docs.pytorch.org/docs/2.15/autograd.html) — 이상 탐지.
- [PyTorch AMP](https://docs.pytorch.org/docs/2.15/amp.html) — 기울기 스케일링과 autocast.
