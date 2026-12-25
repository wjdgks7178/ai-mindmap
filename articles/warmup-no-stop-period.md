# 워밍업 기간

> 학습·반복 초기에는 점수가 불안정하므로, 처음 일정 구간은 멈춤 판정을 아예 하지 않는 장치다. Keras `EarlyStopping`에서는 `start_from_epoch`가 이 역할을 한다.

## 쉽게 말하면
달리기 시작 직후의 기록은 몸이 덜 풀려 들쭉날쭉하다. 첫 5분 기록을 보고 "오늘은 안 되겠다"며 접으면 억울하다. 그래서 처음 몇 분은 심판이 호루라기를 불지 못하게 한다.

## 자세히
- **왜 필요한가**: 학습 초반에는 손실이 크게 흔들리거나 일시적으로 정체한다. 이때 patience 카운터가 쌓이면 제대로 학습도 하기 전에 멈춘다.
- **Keras**: `start_from_epoch`(기본 0) = 모니터링을 시작하기 전에 건너뛸 에폭 수. 이 기간에는 early stopping이 발동하지 않는다(공식 문서, 2026-12 확인).
- **비슷한 개념**: 학습률 워밍업(learning rate warmup)은 *학습률*을 서서히 올리는 별개의 기법이다. 이름은 비슷하나 멈춤 규칙과 무관하다.
- **에이전트 루프 적용**: 첫 N회 시도는 탐색 단계로 보고 "정체" 판정을 유예한다. 단, 워밍업이 길면 낭비가 늘므로 `max_iterations`로 상한을 둔다.
- 설정 팁: 점수가 안정되는 데 걸리는 에폭 수(학습 곡선에서 확인)보다 약간 길게. 워밍업 + patience가 최소 실행 횟수가 된다.

## 그림으로 보기
```mermaid
flowchart LR
  A["1회차 ~ N회차<br/>워밍업"] -->|"판정 안 함"| B["N+1회차부터<br/>정체 감시"]
  B --> C{"patience 초과?"}
  C -->|예| D["멈춤"]
  C -->|아니오| B
```

## 예시
```python
keras.callbacks.EarlyStopping(monitor="val_loss", patience=5, start_from_epoch=10)
# 최소 15에폭은 돈다(워밍업 10 + patience 5 기준의 하한 근사)
```
엄밀히는 워밍업 이후 5에폭 연속 개선이 없어야 멈추므로 최소 약 11~15에폭 사이에서 종료가 가능하다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 워밍업 기간(start_from_epoch) | 멈춤 판정을 미룸 |
| 학습률 워밍업 | 학습률을 서서히 올림(별개) |
| [min_delta와 patience](#min-delta-patience) | 판정 규칙 자체 |
| [진척 점수 설계](#progress-score-design) | 무엇을 잴지 |

## 더 읽을거리
- [Keras EarlyStopping](https://keras.io/api/callbacks/early_stopping/) — `start_from_epoch` 정의(직접 읽음).
