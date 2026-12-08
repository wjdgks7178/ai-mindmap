# 그래디언트 누적 (마이크로배치)

> 큰 배치가 GPU 메모리에 안 들어갈 때, 작은 마이크로배치의 기울기를 여러 번 **더해 모았다가** 한 번에 가중치를 갱신해 큰 배치와 같은 효과를 내는 기법.

## 쉽게 말하면
식당 주문서 32장을 한 번에 요리할 수 없어서 8장씩 네 번 나눠 요리하되, 맛 평가 메모는 네 번 모두 모은 뒤에 레시피를 한 번만 고치는 것과 같다. 한 번에 다루는 양은 작지만 결정은 32장 기준이다.

## 자세히
(Hugging Face Gradient accumulation 문서 기준)
- **동작**: 미니배치마다 forward→backward로 기울기를 `.grad`에 더하고(G₁+G₂+…), n번 쌓은 뒤에만 `optimizer.step()`과 `zero_grad()`를 한다. 장치당 배치 8, 누적 4번이면 유효 배치 32.
- **쓰는 때**: 큰 배치가 메모리에 안 들어갈 때만. 진짜 큰 배치보다 *처리량이 좋아지지는 않는다*(문서).
- **손실 정규화가 핵심**: Trainer는 기본으로 손실을 누적 횟수로 나눈다. 커스텀 손실에서는 `num_items_in_batch`로 **예측 대상 토큰 수** 기준으로 나눠야 한다(고정 횟수가 아니라). 마이크로배치마다 토큰 수가 다를 때(길이가 다른 문장) 횟수로 나누면 가중이 어긋난다. 인과 언어 모델은 한 칸 밀린 라벨 기준으로 센다.
- **직접 검증(NumPy 선형회귀 기울기)**: 크기 같은 4조각(8개씩)은 "합 ÷ 전체 수"와 "조각 평균의 평균" 둘 다 전체 배치 기울기와 일치. 30개+2개처럼 조각 크기가 다르면 평균의 평균은 **틀리고**(False), 크기로 가중해 전체 수로 나눠야 맞다(True).
- **원리**: [그래프 안 합산](#gradient-accumulation-in-graph)과 같은 덧셈 규칙이 반복 사이에도 적용되어, `.grad`가 자동으로 누적되는 성질을 이용한다. [GPU 메모리 구성](#gpu-memory-budget-training)에서 활성값을 줄이는 대표 방법이다.
- **주의(일반 지식)**: 배치 정규화처럼 배치 통계를 쓰는 층은 마이크로배치 크기에 영향을 받는다.

## 그림으로 보기
```mermaid
flowchart LR
    M1["마이크로배치 1"] --> G1["기울기 G₁"]
    M2["마이크로배치 2"] --> G2["G₁+G₂"]
    M3["마이크로배치 3"] --> G3["G₁+G₂+G₃"]
    M4["마이크로배치 4"] --> G4["합계"]
    G1 --> G2 --> G3 --> G4 --> U["optimizer.step()"]
    U --> Z["zero_grad()"]
```

```mermaid
flowchart TD
    A["유효 배치 = 장치당 배치 × 누적 횟수 × GPU 수"] --> B["예: 8 × 4 = 32"]
```

## 예시
```python
args = TrainingArguments(per_device_train_batch_size=8,
                         gradient_accumulation_steps=4)   # 유효 배치 32
# 직접 구현
for i, batch in enumerate(loader):
    loss = model(batch).loss / accum_steps
    loss.backward()
    if (i + 1) % accum_steps == 0:
        opt.step(); opt.zero_grad()
```
- 교육 포인트: "GPU가 작아도 큰 배치를 흉내 낼 수 있다, 대신 시간이 더 걸린다."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 그래디언트 누적 | 시간을 써서 배치 효과를 얻음 |
| [체크포인팅](#selective-activation-checkpointing) | 계산을 써서 활성값 메모리를 줄임 |
| 데이터 병렬 | GPU를 더 써서 배치를 키움 |
| [그래프 내 기울기 합산](#gradient-accumulation-in-graph) | 한 번의 역전파 안에서 경로를 합침 |

## 더 읽을거리
- [Hugging Face: Gradient accumulation](https://huggingface.co/docs/transformers/grad_accumulation) — 유효 배치, 손실 정규화, `num_items_in_batch`.
