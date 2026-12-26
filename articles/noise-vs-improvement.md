# 노이즈와 개선 구분

> 학습 중 검증 점수가 조금 좋아졌다고 해서 모두 "진짜 개선"은 아니다. **min_delta**(개선으로 인정할 최소 변화량)를 두어 에폭마다 흔들리는 노이즈를 걸러 내고, 조기 종료(early stopping)가 노이즈에 휘둘리지 않게 하는 설정이다.

## 쉽게 말하면
체중계가 매일 ±0.2kg씩 흔들리는데 0.1kg 줄었다고 "다이어트 성공"이라고 하면 속는 것이다. "0.5kg 이상 줄어야 진짜 변화"라는 기준(min_delta)을 정해 두면 오차 수준의 변화는 무시할 수 있다.

## 자세히
- **Keras EarlyStopping 문서**(직접 읽음, 2026-12): `monitor`(감시할 값, 기본 `val_loss`), **`min_delta`**("개선으로 인정할 감시 값의 최소 변화. 절대 변화가 min_delta보다 작으면 개선 없음으로 센다", 기본 0), **`patience`**("개선 없이 지나간 에폭 수가 이 값이 되면 학습 중단", 기본 0), `restore_best_weights`(최고 에폭의 가중치 복원, 기본 False), `start_from_epoch`(감시 시작 전 대기, 워밍업), `baseline` 등. 문서 예: `patience=3`일 때 4에폭만 돌고 멈춘다.
- **직접 시뮬레이션**(이 글의 간단한 구현: 개선 = 새 값이 최고값보다 min_delta 넘게 낮을 때, patience 3): 검증 손실 `[0.80, 0.60, 0.52, 0.505, 0.5049, 0.5048, 0.5047, 0.50, 0.49, 0.48]`에서
  - `min_delta=0`: 미세 변화(0.5049…)도 개선으로 세어 **끝까지(10에폭)** 학습, 최고 0.48.
  - `min_delta=0.005`: 4~7에폭의 0.0001 수준 변화를 노이즈로 보고 **7에폭에서 종료**, 최고 0.505 — 이후의 실제 개선(0.50→0.48)은 놓친다.
  - 즉 **min_delta를 너무 크게 하면 조기에 멈추고, 너무 작으면 노이즈에 속아 계속 학습**한다. 정답은 데이터·지표의 변동 폭에 맞춰 정한다.
- **정하는 법**(이 지도의 정리): ① 같은 설정으로 시드만 바꿔 여러 번 학습해 검증 지표의 **표준편차**를 본다 ② min_delta를 그 변동 폭 이하(예: 표준편차의 0.5~1배)로 잡는다 ③ patience는 학습 곡선의 정체·재상승 패턴을 보고 정한다 ④ 학습 초반 워밍업에는 `start_from_epoch`를 쓴다 ⑤ `restore_best_weights=True`로 최고 에폭을 복원.
- **한계**: 검증 세트가 작으면 지표 자체가 흔들린다. 노이즈 판단은 검증 데이터 크기와 지표 특성(손실 vs 정확도)에 의존한다.

## 그림으로 보기
```mermaid
flowchart TD
  V["에폭마다 검증 값"] --> D{"최고값 대비 개선 > min_delta ?"}
  D -->|"예"| R["개선: 대기 카운터 0으로"]
  D -->|"아니오"| W["카운터 +1"]
  W --> P{"카운터 ≥ patience?"}
  P -->|"예"| S["학습 중단 + 최고 가중치 복원"]
  P -->|"아니오"| V
  R --> V
```

## 예시
```python
cb = keras.callbacks.EarlyStopping(monitor="val_loss", min_delta=0.002,
        patience=5, restore_best_weights=True, start_from_epoch=3)
model.fit(X, y, validation_split=0.2, epochs=100, callbacks=[cb])
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| min_delta | 개선으로 인정할 최소 폭 |
| patience | 개선 없이 기다릴 에폭 수 |
| 조기 종료 | 두 값으로 학습을 멈추는 기법 |
| [min_delta와 patience](#min-delta-patience) | 상위 설정 |

## 더 읽을거리
- [Keras EarlyStopping](https://keras.io/api/callbacks/early_stopping/) — 인자 설명과 예제.
