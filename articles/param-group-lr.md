# 파라미터 그룹별 학습률

> 옵티마이저에 파라미터를 **여러 그룹(dict 목록)** 으로 나눠 넘기고, 그룹마다 학습률(lr)·weight decay 같은 옵션을 따로 정하는 기능. "앞쪽 층은 작게, 새로 붙인 머리는 크게" 같은 층별 학습률을 구현하는 도구다.

## 쉽게 말하면
한 반에 이미 잘하는 학생(사전학습된 몸통)과 새로 온 학생(새로 붙인 분류 머리)이 있다. 둘에게 같은 속도로 가르치면 잘하는 학생은 헷갈리고 새 학생은 못 따라온다. 그룹별 학습률은 학생마다 진도 속도를 따로 정하는 반 편성표다.

## 자세히
- **PyTorch 방식**(공식 optim 문서 2.16판 "Per-parameter options" 직접 읽음, 2026-12): 옵티마이저에 파라미터 이터러블 대신 **dict 목록**을 넘긴다. 각 dict는 `params` 키에 해당 그룹의 파라미터를 담고, 나머지 키(`lr`, `weight_decay` 등)는 그 그룹의 옵션이 된다. 키워드 인자로 준 옵션은 그룹이 덮어쓰지 않은 항목의 기본값이 된다.
- **문서 예**: `optim.SGD([{'params': model.base.parameters(), 'lr': 1e-2}, {'params': model.classifier.parameters()}], lr=1e-3, momentum=0.9)` — base는 lr 1e-2, classifier는 기본 1e-3, momentum 0.9는 전체 공통. (문서 예시 값이며 "base를 크게" 쓴 예다. 미세조정에서는 보통 반대로 몸통을 작게, 머리를 크게 잡는다. 이는 이 지도의 [층별 차등 학습률](#discriminative-learning-rate) 설명 참고.)
- **사용 패턴**: ① 몸통 `lr=1e-5` ~ 머리 `lr=1e-3`처럼 층 깊이별 ② 편향·정규화 층은 `weight_decay=0` ③ 해동 단계에서 새 그룹 추가([해동 스케줄](#unfreezing-schedule)).
- **스케줄러 연동**: 학습률 스케줄러는 그룹마다 따로 값을 계산하며, `optimizer.param_groups[i]['lr']`로 현재 값을 볼 수 있다.
- **주의**: 한 파라미터가 두 그룹에 중복되면 오류가 난다. 동결한 파라미터를 빼 두면 옵티마이저 상태 메모리도 줄어든다.

## 그림으로 보기
```mermaid
flowchart LR
  M["모델"] --> B["몸통 파라미터"]
  M --> H["새 머리 파라미터"]
  B --> G1["그룹1: lr 작게"]
  H --> G2["그룹2: lr 크게"]
  G1 --> O["옵티마이저"]
  G2 --> O
```

## 예시
```python
opt = torch.optim.AdamW([
  {"params": model.backbone.parameters(), "lr": 1e-5},
  {"params": model.head.parameters(),     "lr": 1e-3},
], weight_decay=0.01)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 파라미터 그룹 | 옵티마이저 안에서 옵션을 나누는 단위 |
| [층별 차등 학습률](#discriminative-learning-rate) | 그룹을 이용해 구현하는 전략 |
| lr 스케줄러 | 시간에 따라 lr 변화. 그룹별 적용 가능 |
| requires_grad=False | 아예 갱신하지 않음 |

## 더 읽을거리
- [PyTorch torch.optim 문서](https://docs.pytorch.org/docs/2.16/optim.html) — Per-parameter options 절.
