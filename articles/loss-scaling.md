# 손실 스케일링 (loss scaling)

> fp16 학습에서 **손실에 큰 상수(예: 1024)를 곱해 작은 그래디언트가 0으로 사라지는 것(underflow)을 막고**, 가중치를 갱신하기 전에 다시 나누어 원래 크기로 되돌리는 기법.

## 쉽게 말하면
아주 가는 글씨는 복사기(fp16)에서 흐려져 사라진다. 그래서 원본을 **확대 복사**해서 글씨를 살리고, 마지막에 원래 크기로 줄여 읽는다. 확대 배율이 손실 스케일이다.

## 자세히
- **배경**: Micikevicius 등 *Mixed Precision Training*(arXiv 1710.03740, 초록 직접 읽음)은 가중치·활성값·그래디언트를 IEEE 반정밀도(fp16)로 학습하면서 두 기법을 제안한다. ① **FP32 마스터 가중치**: 단정밀도 사본에 갱신을 누적하고 순전파·역전파용으로만 반정밀도로 반올림. ② **손실 스케일링**: 반정밀도의 좁은 범위에서 사라질 그래디언트 정보를 보존. 메모리를 거의 2배 줄인다고 보고(속도 향상은 초록에서 측정 수치 없음).
- **직접 확인한 fp16 한계(numpy)**: 가장 작은 정규값 약 6.1e-5, 최대 65,504, 최소 비정규값 2⁻²⁴ ≈ 6e-8. 그래디언트 값 **1e-8은 fp16에서 0이 된다.** 1024배 곱하면 1.025e-5로 표현되고, 다시 1024로 나누면 약 1.0012e-8로 거의 복원된다. 반대로 70,000은 `inf`로 넘친다.
- **정적 vs 동적**: 고정 배율은 단순하지만 모델마다 맞는 값이 다르다. **동적 스케일링**은 inf/NaN이 나오면 그 스텝을 건너뛰고 배율을 줄이며, 한동안 안정적이면 배율을 키운다(PyTorch `GradScaler`가 이 방식).
- **bf16·fp8과의 관계**: bf16은 지수 비트가 fp32와 같아 범위가 넓어 보통 손실 스케일링이 필요 없다. FP8(E4M3·E5M2, arXiv 2209.05433)은 범위가 더 좁아 텐서별 스케일 관리가 사실상 필수다(해석) → [fp8 학습](#fp8-training).
- **주의**: 스케일을 곱한 그래디언트로 클리핑·옵티마이저를 쓰면 안 된다 — 클리핑 전에 **unscale**.

## 그림으로 보기
```mermaid
flowchart LR
    L["손실"] -->|"× S"| SL["스케일된 손실"] --> BP["fp16 역전파"] --> G["스케일된 그래디언트"] -->|"÷ S"| U["원래 크기"] --> O["fp32 마스터 가중치 갱신"]
```
```mermaid
flowchart TD
    C{"그래디언트에 inf·NaN?"} -->|"예"| D["스텝 건너뛰기 + S 줄이기"]
    C -->|"아니오, 한동안 안정"| E["S 키우기"]
    C -->|"아니오"| F["정상 갱신"]
```

## 예시
```python
scaler = torch.amp.GradScaler()
with torch.autocast("cuda", dtype=torch.float16):
    loss = model(x).loss
scaler.scale(loss).backward()
scaler.unscale_(optimizer)
torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
scaler.step(optimizer); scaler.update()
```
bf16로 바꾸면 `GradScaler` 없이도 같은 코드가 보통 돈다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [fp16/bf16 정밀도](#numerical-precision-fp16-bf16) | 숫자 형식. 손실 스케일링은 fp16의 보완책 |
| [혼합 정밀도 학습](#mixed-precision-training) | 상위 기법 묶음 |
| [fp8 학습](#fp8-training) | 더 좁은 범위, 텐서별 스케일 |
| 그래디언트 클리핑 | 폭주 방지. unscale 후 적용 |

## 더 읽을거리
- [Mixed Precision Training (arXiv 1710.03740)](https://arxiv.org/abs/1710.03740) — 마스터 가중치·손실 스케일링(초록 직접 읽음).
- [FP8 Formats for Deep Learning (arXiv 2209.05433)](https://arxiv.org/abs/2209.05433) — E4M3·E5M2(초록 직접 읽음).
