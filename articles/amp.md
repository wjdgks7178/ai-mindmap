# 자동 혼합 정밀도 AMP

> 프레임워크가 연산마다 16비트와 32비트를 알아서 골라 주는 기능. PyTorch에서는 `torch.autocast`(+ FP16이면 `GradScaler`) 몇 줄로 켠다.

## 쉽게 말하면
요리 자동 주문 시스템과 같다. 큰 고기 손질(행렬곱)은 빠른 대량 주방(16비트)에 맡기고, 간 맞추기(softmax·loss)처럼 민감한 일은 정밀한 주방(32비트)에 맡긴다. 사용자는 "자동으로 해 줘"만 켜면 된다.

## 자세히
(PyTorch 2.15 문서 기준)
- **`torch.autocast`**: 컨텍스트 매니저. 조건에 맞는 연산만 낮은 정밀도로 돌린다. 기본 dtype은 CUDA에서 `float16`, CPU에서 `bfloat16`. 모델·입력에 `.half()`를 직접 호출하지 않는다.
- **적용 범위**: 순전파와 손실 계산만 감싼다. `backward()`는 컨텍스트 밖에서 호출한다.
- **연산별 dtype (CUDA)**
  - float16: `linear`, `matmul`, `mm`, `bmm`, `addmm`, `conv`, RNN 셀.
  - float32: `exp`, `log`, `softmax`, `layer_norm`, `sum`, `pow`, `cross_entropy`, `mse_loss` 등 수치에 민감한 연산.
  - 여러 입력 연산(`dot`, `scatter_add` 등)은 입력 중 가장 넓은 타입.
- **`GradScaler`**: FP16 기울기 언더플로를 막으려 손실에 스케일을 곱한 뒤 옵티마이저 갱신 전에 풀고, inf/NaN이 나오면 그 스텝을 건너뛴다. CPU의 bfloat16은 autocast만으로 충분하다고 문서가 말한다.
- **주의**: `binary_cross_entropy`·`BCELoss`는 autocast에서 오류 → `BCEWithLogitsLoss` 사용. in-place 연산과 `out=`는 autocast되지 않는다.
- 문서가 "가중치가 FP32로 남는다"고 직접 못 박은 문장은 확인하지 못했다. 가중치와 옵티마이저는 기본 정밀도로 만들고 autocast는 연산 정밀도만 정한다는 구조이며, [마스터 가중치](#master-weights)와 같은 방향이다(해석).

## 그림으로 보기
```mermaid
flowchart TD
    I["입력"] --> A["autocast 영역"]
    A --> F["순전파: matmul은 FP16<br/>softmax는 FP32"]
    F --> L["손실 계산"]
    L --> S["scaler.scale 후 backward"]
    S --> O["scaler.step: 풀고 갱신"]
    O --> U["scaler.update: 스케일 조정"]
```

```mermaid
flowchart LR
    B["BF16"] --> N["autocast만"]
    H["FP16"] --> M["autocast + GradScaler"]
```

## 예시
```python
scaler = torch.amp.GradScaler("cuda")
for x, y in data:
    optimizer.zero_grad()
    with torch.autocast(device_type="cuda"):
        loss = loss_fn(model(x), y)
    scaler.scale(loss).backward()
    scaler.step(optimizer)
    scaler.update()
```
- 교육 실습: 위 루프에 autocast를 껐다 켜며 속도·GPU 메모리를 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| AMP | 연산별 자동 정밀도 선택 |
| `.half()` | 모델 전체를 16비트로 강제 변환(수동, 위험) |
| [손실 스케일링](#loss-scaling) | AMP 안에서 FP16 기울기를 지키는 장치 |
| [낮은 정밀도 연산](#low-precision-compute) | 상위 개념 |

## 더 읽을거리
- [PyTorch AMP 문서](https://docs.pytorch.org/docs/2.15/amp.html) — autocast 규칙, 연산별 dtype, 주의점.
- [PyTorch AMP 예제](https://docs.pytorch.org/docs/2.15/notes/amp_examples.html) — GradScaler 학습 루프.
