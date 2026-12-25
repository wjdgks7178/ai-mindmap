# 최고본 체크포인트

> 점수가 지금까지의 최고를 갱신할 때마다 그 시점의 상태(모델·산출물)를 저장해 두는 패턴. 이후 성능이 떨어져도 최고본으로 돌아갈 수 있다.

## 쉽게 말하면
게임에서 최고 기록을 깰 때마다 자동 저장하는 슬롯이다. 이후 실수로 망해도 최고 기록 시점의 저장 파일에서 다시 시작하면 된다.

## 자세히
(PyTorch Lightning `ModelCheckpoint` 문서 직접 확인 2026-12)
- **monitor + mode**: 감시 지표(`monitor`)와 방향(`mode="min"` 손실, `"max"` 정확도)을 정한다. `monitor`가 `None`(기본)이면 마지막 에폭만 저장하므로 최고본 보존이 안 된다.
- **save_top_k**: 점수 상위 k개를 보관(0은 저장 안 함, -1은 모두 저장). k=1이면 최고본 하나만 남는다.
- **save_last**: 최신 상태도 `last.ckpt`로 따로 저장해 중단된 학습을 이어 가는 용도로 쓴다(최고본과 구분).
- **파일 이름 템플릿**: `'{epoch}-{val_loss:.2f}'`처럼 점수를 이름에 넣는다. 지표 이름에 `/`가 있으면 폴더가 생기므로 `auto_insert_metric_name=False`.
- **학습 후 조회**: `best_model_path`, `best_model_score`로 최고본 경로와 점수를 얻는다.
- **에이전트 루프에 옮기기(이 지도의 정리)**: 회차마다 점수를 매기고, 최고 점수를 넘으면 그 회차의 산출물(코드, 문서, 설정)을 저장한다. 종료 때 마지막 회차가 아니라 **최고 회차**를 보고한다([최고 회차 보고](#best-iteration-report)). 점수 자체가 속임수에 취약하면 최고본도 속임수일 수 있으니 [진척 점수 설계](#progress-score-design)에서 점검.
- **주의**: 매 갱신마다 저장하면 디스크가 늘고 I/O 부담이 있다. top-k로 제한한다.

## 그림으로 보기
```mermaid
flowchart TD
  T["회차 실행·점수 측정"] --> Q{"최고 점수 갱신?"}
  Q -->|예| S["최고본 저장"]
  Q -->|아니오| N["다음 회차"]
  S --> N
  N --> E{"종료?"}
  E -->|아니오| T
  E -->|예| R["최고본을 결과로 사용"]
```

## 예시
```python
from lightning.pytorch.callbacks import ModelCheckpoint
ckpt = ModelCheckpoint(monitor="val_loss", mode="min", save_top_k=1,
                       filename="{epoch}-{val_loss:.2f}", save_last=True)
# 학습 후: ckpt.best_model_path, ckpt.best_model_score
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 최고본 체크포인트 | 점수 최고 시점을 파일로 보존 |
| [restore_best_weights](#restore-best-weights) | 멈춘 뒤 메모리의 최고 가중치 복원 |
| 마지막 체크포인트(last) | 최신 상태. 재개용 |
| 모델 버전 관리 | 배포용 모델 이력. 학습 중 저장과 다름 |

## 더 읽을거리
- [Lightning ModelCheckpoint](https://lightning.ai/docs/pytorch/stable/api/lightning.pytorch.callbacks.ModelCheckpoint.html) — monitor·save_top_k·best_model_path(직접 읽음).
- [Keras EarlyStopping](https://keras.io/api/callbacks/early_stopping/) — 복원 옵션 비교(직접 읽음).
