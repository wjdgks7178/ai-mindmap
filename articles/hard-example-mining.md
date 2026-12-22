# 어려운 예제 마이닝

> 손실이 큰(틀린) 예제를 골라 미니배치를 구성하는 전통 기법(OHEM 등). 쉬운 예제를 **버린다**는 점이 초점 손실(쉬운 예제를 **줄여서 반영**)과 다르다.

## 쉽게 말하면
오답 노트만 풀고 쉬운 문제는 아예 안 푸는 공부법이다. 초점 손실은 쉬운 문제도 풀되 점수를 아주 작게 주는 방식이다.

## 자세히
(Focal Loss 논문 기준)
- **OHEM(Online Hard Example Mining)**: 각 예제를 손실로 점수화 → NMS(비최대 억제)를 적용 → 손실이 가장 큰 예제로 미니배치를 구성. NMS 임계값과 배치 크기를 조절.
- **SSD 변형**: NMS 후 미니배치의 양성:음성 비율을 1:3으로 강제해 양성이 충분하도록 함.
- **FL과의 차이**: OHEM은 오분류 예제를 강조하지만 **쉬운 예제를 완전히 버린다**. FL은 모든 예제를 쓰되 쉬운 것을 깎는다.
- **비교 결과(논문 Table 1d)**: ResNet-101-FPN에서 FL이 최선의 OHEM 변형보다 **AP 3점 이상** 높았다.
- 과거에는 부트스트래핑·하드 네거티브 마이닝이 같은 계열(논문 서술).
- 추천 시스템의 [어려운 음성 채굴](#hard-negative-mining-implicit)과 같은 발상이다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    E["전체 예제"] --> S["손실로 점수화 + NMS"] --> H["손실 큰 예제로 배치 구성"]
```
```mermaid
flowchart TD
    A["OHEM: 쉬운 예제 폐기"] --- B["Focal Loss: 쉬운 예제 가중 감소"]
```

## 예시
```python
loss = per_example_loss(preds, targets)
idx = torch.topk(loss, k=B).indices      # 손실 큰 B개만 역전파
loss[idx].mean().backward()
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| OHEM | 쉬운 예제 버림 |
| [Focal Loss](#modulating-factor-gamma) | 쉬운 예제 가중 감소 |
| 샘플링(1:3 비율) | 양·음성 수 고정 |

## 더 읽을거리
- [Focal Loss for Dense Object Detection (arXiv 1708.02002)](https://arxiv.org/abs/1708.02002) — OHEM과 비교.
