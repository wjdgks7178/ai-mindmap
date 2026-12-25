# 진척 점수 설계

> 반복 작업이 "나아지고 있는가"를 판단하려면 무엇을 숫자로 잴지 정해야 한다. 이 숫자가 진척 점수이고, 멈춤 규칙(min_delta·patience)은 전부 이 점수 위에서 돌아간다.

## 쉽게 말하면
다이어트 중 몸무게만 보면 근육이 늘어도 "정체"로 보이고, 줄넘기 횟수만 보면 살이 빠지는지 모른다. 무엇을 재느냐가 "잘 되고 있다"의 정의를 바꾼다. 점수를 잘못 고르면 멈춤 규칙이 아무리 정교해도 엉뚱한 때 멈추거나 끝없이 돈다.

## 자세히
좋은 진척 점수의 조건:
- **목표와 같은 방향**: 최종적으로 원하는 결과(예: 테스트 통과 수, 검증 손실)를 반영한다. 작업 중간 지표(줄 수, 시도 횟수)는 진척이 아니다.
- **방향이 명확**: 커져야 좋은지(정확도), 작아져야 좋은지(손실) 정한다. Keras `EarlyStopping`의 `mode`는 `min`/`max`/`auto`(이름으로 추정)다.
- **노이즈보다 큰 눈금**: 점수가 매번 조금씩 흔들리면 `min_delta`를 그 흔들림보다 크게 잡아야 한다.
- **학습에 쓰지 않은 데이터로 측정**: 학습 손실은 계속 내려가므로 검증 지표를 본다(Keras 기본 `monitor="val_loss"`).
- **쉽게 속일 수 없을 것**: 에이전트 작업에서 "통과한 테스트 수"만 보면 테스트를 지워서 점수를 올릴 수 있다. 보조 지표나 사람 점검을 섞는다.

프레임워크 확인 사항(공식 문서, 2026-12 확인):
- Keras: `monitor`는 `logs`에 있어야 하고, `min_delta` 미만의 변화는 개선이 아니며, `patience`는 에폭 수, `restore_best_weights=True`면 최고 시점 가중치로 되돌린다.
- PyTorch Lightning: `patience`는 에폭이 아니라 **검증 횟수**다. `stopping_threshold`(목표 도달 시 즉시 종료), `divergence_threshold`(너무 나빠지면 종료), `check_finite`(NaN이면 종료)도 있다.

## 그림으로 보기
```mermaid
flowchart LR
  A["한 번 실행"] --> B["진척 점수 측정"]
  B --> C{"best보다<br/>min_delta 이상 좋아짐?"}
  C -->|예| D["best 갱신·카운터 0"]
  C -->|아니오| E["정체 카운터 +1"]
  E --> F{"patience 도달?"}
  F -->|예| G["멈춤"]
  F -->|아니오| A
  D --> A
```

## 예시
```python
# 정확도(클수록 좋음)를 노이즈 0.002보다 큰 눈금으로 감시
keras.callbacks.EarlyStopping(
    monitor="val_accuracy", mode="max",
    min_delta=0.005, patience=5, restore_best_weights=True)
```
에이전트 루프라면: 점수 = (통과 테스트 수 − 새로 깨진 테스트 수), 3회 연속 개선 없으면 사람에게 넘긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 진척 점수 | 무엇을 잴지 (측정 대상) |
| [min_delta와 patience](#min-delta-patience) | 그 점수로 언제 멈출지 (판정 규칙) |
| 손실(loss) | 최적화가 직접 줄이는 값. 사람 목표와 다를 수 있음 |
| 평가 지표 | 최종 성과 보고용. 진척 점수로 쓰기도 함 |

## 더 읽을거리
- [Keras EarlyStopping](https://keras.io/api/callbacks/early_stopping/) — monitor·min_delta·patience·mode 정의(직접 읽음).
- [PyTorch Lightning Early Stopping](https://lightning.ai/docs/pytorch/stable/common/early_stopping.html) — patience가 검증 횟수 단위, 임계값 옵션(직접 읽음).
