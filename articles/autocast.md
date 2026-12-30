# autocast 자동 혼합 정밀도

> PyTorch의 `torch.autocast`는 **연산마다 알맞은 정밀도(float16·bfloat16·float32)를 자동으로 골라** 혼합 정밀도로 실행하게 하는 컨텍스트 매니저다. 행렬 곱은 낮은 정밀도로 빠르게, 수치에 민감한 연산은 float32로 안전하게 처리한다.

## 쉽게 말하면
요리에서 큰 덩어리 썰기는 빠르게 대충(낮은 정밀도), 소금 간 맞추기는 정밀하게(높은 정밀도) 하는 것과 비슷하다. autocast는 작업마다 자동으로 속도와 정확도의 균형을 고른다.

## 자세히
(PyTorch 문서 "Automatic Mixed Precision package - torch.amp"(2.16 버전)를 직접 읽었다. 연산 목록과 지원 장치는 버전에 따라 달라질 수 있다.)
- **하는 일(문서)**: 컨텍스트 매니저 또는 데코레이터로 스크립트의 일부를 혼합 정밀도로 실행한다. 각 연산이 속도와 정확도를 맞추는 dtype으로 실행된다. 문서는 **네트워크의 순전파(손실 계산 포함)만 감싸라**고 권한다. 역전파는 autocast 밖에서 한다.
- **CUDA에서(문서)**
  - **float16으로**: `mm`, `matmul`, `bmm`, `linear`, `addmm`, `conv1d/2d/3d`, RNN 셀 등 행렬 곱·합성곱.
  - **float32로**: `exp`, `log`, `softmax`, `layer_norm`, `sum`, `norm`, `cross_entropy`, `mse_loss`, `nll_loss` 같이 수치에 민감한 연산.
  - **가장 넓은 입력 타입으로 승격**: `addcmul`, `cross`, `dot`, `index_put` 등. 입력이 모두 float16이면 float16, 하나라도 float32면 모두 float32.
  - 목록에 없는 연산은 입력의 dtype으로 실행. `binary_cross_entropy`·`BCELoss`는 autocast 영역에서 오류이므로 `binary_cross_entropy_with_logits`를 쓴다.
- **CPU에서(문서)**: 합성곱, `bmm`, `mm`, `linear`, `matmul`, `scaled_dot_product_attention`은 **bfloat16**, 손실 함수·FFT·선형대수 연산 다수는 float32.
- **GradScaler(문서)**: float16에서는 작은 기울기가 표현되지 않고 0이 되는 언더플로 위험이 있어 `GradScaler`가 역전파 전에 손실에 **스케일**을 곱하고 옵티마이저 전에 되돌린다. float16 AMP는 보통 `torch.autocast`와 `GradScaler`를 함께 쓴다. CPU bfloat16 훈련은 `autocast`만 쓴다고 문서는 말한다. CUDA에서 bfloat16과 GradScaler 관계는 문서가 직접 다루지 않았다.
- **기본 dtype(문서)**: CUDA는 float16, CPU는 bfloat16. 지원 장치는 `cuda`, `cpu`, `mtia`, `maia`, `xpu`, `hpu`.
- **누적 정밀도와의 연결(해석)**: 곱은 낮게, 합산은 높게 하는 원리와 맞닿아 있다([누적 정밀도](#accumulation-precision)).

## 그림으로 보기
```mermaid
flowchart TD
  A["순전파 연산"] --> C{"autocast가 연산 종류를 판단"}
  C -- "matmul·conv" --> L["float16 또는 bfloat16"]
  C -- "softmax·loss·norm" --> F["float32"]
  C -- 기타 --> W["입력 중 가장 넓은 타입"]
```
```mermaid
flowchart LR
  FW["with autocast: 순전파+손실"] --> BW["backward: autocast 밖"]
  BW --> OP["optimizer.step"]
```

## 예시
```python
with torch.autocast(device_type="cuda"):
    outputs = model(inputs)
    loss = loss_fn(outputs, targets)
loss.backward()
optimizer.step()
```
- float16 학습이면 `GradScaler`를 함께 써서 기울기 언더플로를 막는다.
- 교육 활용: 같은 모델을 float32와 autocast로 돌려 속도와 메모리를 비교하는 노트북 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| autocast | 연산별 정밀도 자동 선택 |
| 전체 `.half()` 변환 | 모델 전체를 낮은 정밀도로 바꿈. 불안정할 수 있음 |
| GradScaler | float16 기울기 언더플로를 막는 손실 스케일링 |
| [bfloat16](#bfloat16) | float32와 같은 지수 범위를 가진 16비트 형식 |

## 더 읽을거리
- [PyTorch — Automatic Mixed Precision package (torch.amp)](https://docs.pytorch.org/docs/2.16/amp.html) — autocast의 연산 목록, GradScaler, 예제(직접 읽음).
