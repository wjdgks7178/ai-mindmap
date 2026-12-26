# 고정 층의 배치 정규화

> 미세조정에서 층을 "얼려도"(`requires_grad=False`) 배치 정규화(BatchNorm) 층의 **러닝 통계(평균·분산)는 계속 바뀐다**. 통계까지 고정하려면 해당 층을 eval 모드로 둬야 한다.

## 쉽게 말하면
학생의 답안지(가중치)에는 자물쇠를 걸었는데, 그 학생이 보는 "채점 기준표"(BN 통계)는 새 시험지가 들어올 때마다 슬쩍 고쳐 쓰이는 상황이다. 자물쇠(`requires_grad=False`)는 답안지만 잠그고 기준표는 못 잠근다. 기준표를 잠그려면 "시험 모드(eval)"로 바꿔야 한다.

## 자세히
- **두 종류의 값**: BN 층에는 학습되는 **파라미터**(γ=weight, β=bias, 기울기로 갱신)와, 기울기와 무관하게 순전파 때 갱신되는 **버퍼**(running_mean, running_var)가 있다.
- **PyTorch 동작**(공식 문서 BatchNorm2d 2.16판 직접 읽음, 2026-12): 학습 모드에선 배치 통계로 정규화하고, 이동평균(기본 momentum=0.1, 이 momentum은 옵티마이저의 momentum과 다른 개념)으로 러닝 통계를 갱신한다. 평가 모드에선 저장된 러닝 통계로 정규화한다. `track_running_stats=False`면 평가 때도 배치 통계를 쓴다.
- **함정**: `requires_grad=False`는 γ·β의 갱신만 막는다. 모델이 `train()` 모드이면 러닝 통계는 새 데이터 쪽으로 계속 흘러간다(PyTorch 포럼 답변들의 공통 설명, 검색으로 확인). 사전학습 통계가 소규모 데이터셋 통계로 덮어써져 성능이 흔들릴 수 있다.
- **해결**: 고정할 BN 모듈만 `.eval()`로 두거나 timm의 `freeze_batch_norm_2d` 같은 헬퍼를 쓴다. 전체 `model.eval()`은 드롭아웃까지 꺼 버린다. `model.train()`을 호출하면 BN이 다시 학습 모드로 돌아가므로, 매 에폭 `train()` 직후에 BN을 다시 eval로 돌리는 순서를 지킨다(포럼 조언).
- **언제 고정하나**: 배치가 매우 작거나(통계가 불안정) 사전학습 분포를 유지하고 싶을 때. 데이터가 충분하고 배치가 크면 통계를 갱신해 새 도메인에 적응시키기도 한다(경험칙, 정설 아님).

## 그림으로 보기
```mermaid
flowchart TD
  F["층 고정 requires_grad=False"] --> W["γ β 가중치: 갱신 안 됨"]
  F --> S{"BN 모드?"}
  S -->|"train"| U["러닝 평균·분산 계속 갱신"]
  S -->|"eval"| K["러닝 통계도 고정"]
```

## 예시
```python
for p in backbone.parameters(): p.requires_grad = False
def freeze_bn(m):
    if isinstance(m, torch.nn.BatchNorm2d): m.eval()
model.train(); model.apply(freeze_bn)   # train() 직후에 호출
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| requires_grad=False | 파라미터 기울기 계산 중단 |
| module.eval() | BN·드롭아웃 동작 모드 전환 |
| torch.no_grad() | 기울기 기록 자체를 끔(추론용) |
| [특징 추출기 고정](#feature-extractor-freezing) | 이 문제가 생기는 상위 기법 |

## 더 읽을거리
- [PyTorch BatchNorm2d 문서](https://docs.pytorch.org/docs/2.16/generated/torch.nn.BatchNorm2d.html) — momentum·러닝 통계 설명.
- [PyTorch 포럼: Proper way of freezing BatchNorm running statistics](https://discuss.pytorch.org/t/proper-way-of-freezing-batchnorm-running-statistics/21275) — 실무 논의(검색 결과로 확인, 본문 일부).
