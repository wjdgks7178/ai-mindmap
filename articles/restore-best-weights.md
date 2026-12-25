# restore_best_weights

> Keras `EarlyStopping`의 옵션. 학습이 멈췄을 때 마지막 에폭의 가중치가 아니라, 감시 지표가 가장 좋았던 에폭의 가중치로 모델을 되돌린다.

## 쉽게 말하면
달리기 훈련에서 기록이 가장 좋았던 날의 컨디션으로 몸을 되돌리는 것과 같다. 멈춘 시점(patience만큼 더 달린 뒤)은 이미 컨디션이 나빠진 상태일 수 있기 때문이다.

## 자세히
(Keras EarlyStopping 공식 문서 직접 확인 2026-12)
- **기본값 `False`**: 학습이 끝난 시점의 마지막 스텝 가중치를 그대로 유지한다. patience가 5라면 최고 에폭에서 **5에폭이나 더 지난** 가중치다.
- **`True`**: 감시 지표(`monitor`)가 가장 좋았던 에폭의 가중치를 복원한다.
- **baseline과의 상호작용(문서)**: `baseline`을 넘는 에폭이 없어도 복원은 일어난다. 기준선을 넘은 에폭이 하나도 없으면 학습은 `patience`만큼 더 돌고, 그 구간 안에서 가장 좋은 에폭을 복원한다.
- **왜 필요한가**: 과적합이 시작된 뒤에 멈추는 것이 early stopping의 구조이므로, 멈춘 시점의 모델은 최고 성능 모델이 아니다. 복원이 그 격차를 메운다.
- **주의**: 복원은 모델 가중치 메모리를 하나 더 들고 있어야 한다(대형 모델에서는 비용). 에이전트 루프 등 가중치 개념이 없는 곳에서는 "최고 회차의 산출물"을 저장했다가 되돌리는 방식으로 같은 효과를 낸다([최고본 체크포인트](#best-so-far-checkpoint)).

## 그림으로 보기
```mermaid
flowchart LR
  E1["에폭 7: 최고 val_loss"] --> E2["에폭 8~12: 개선 없음<br/>patience 5"]
  E2 --> S["12에폭에서 멈춤"]
  S --> R{"restore_best_weights"}
  R -->|True| W7["7에폭 가중치로 복원"]
  R -->|False| W12["12에폭 가중치 유지"]
```

## 예시
```python
cb = keras.callbacks.EarlyStopping(
    monitor="val_loss", patience=5, restore_best_weights=True)
model.fit(x, y, validation_data=(xv, yv), epochs=100, callbacks=[cb])
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| restore_best_weights | 멈춘 뒤 최고 에폭으로 되돌림(메모리 보관) |
| 체크포인트 저장 | 최고 시점을 디스크에 파일로 남김 |
| [best-so-far](#best-so-far-checkpoint) | 점수가 갱신될 때마다 저장하는 일반 패턴 |
| 조기 종료 | 언제 멈출지. 복원은 멈춘 뒤 어떤 상태를 쓸지 |

## 더 읽을거리
- [Keras EarlyStopping](https://keras.io/api/callbacks/early_stopping/) — `restore_best_weights`·`baseline` 설명(직접 읽음).
