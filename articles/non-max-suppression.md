# 비최대 억제 (NMS)

> 물체 탐지기가 한 물체에 대해 겹쳐서 내놓은 여러 박스 중 점수가 가장 높은 것만 남기고, 크게 겹치는 나머지를 지우는 후처리 단계.

## 쉽게 말하면
같은 사진을 열 명이 보고 "고양이는 여기!"라며 비슷한 위치에 동그라미를 쳤다고 하자. 결과 보고서에는 확신이 가장 큰 사람의 동그라미 하나만 싣고, 거의 같은 자리의 나머지는 뺀다. 다만 고양이 두 마리가 붙어 있으면 둘째 고양이의 동그라미까지 "중복"으로 뺄 위험이 있다. 그래서 임계값 설정이 중요하다.

## 자세히
- **알고리즘**(그리디): ① 점수 순으로 박스를 정렬 ② 최고점 박스를 결과에 넣음 ③ 그 박스와 [IoU](#iou-intersection-over-union)가 임계값을 넘는 박스를 제거 ④ 남은 박스가 없을 때까지 반복.
- **torchvision.ops.nms** (공식 문서): 입력은 boxes `[N,4]`(x1,y1,x2,y2), scores `[N]`, `iou_threshold`. IoU가 임계값보다 큰 박스를 버리고, 살아남은 박스의 인덱스를 점수 내림차순으로 돌려준다. 점수가 같으면 CPU와 GPU에서 남는 박스가 다를 수 있다고 문서에 적혀 있다.
- **임계값 선택**: 낮으면(예: 0.3) 붙어 있는 서로 다른 물체까지 지워지고, 높으면(예: 0.7) 중복 박스가 남는다. 흔히 0.5 안팎을 시작점으로 쓰지만 데이터에 맞춰 조정한다(일반적 관행).
- **Soft-NMS** (Bodla 외, 2017, arXiv 1704.04503): 겹친 박스를 지우는 대신 겹친 정도에 비례해 점수를 깎는다. 논문 보고: PASCAL VOC 2007에서 R-FCN·Faster R-CNN 각각 mAP +1.7%p, MS-COCO에서 +1.3%p·+1.1%p, 추가 학습 불필요, 복잡도 동일.
- **클래스별 적용**: 보통 클래스마다 따로 NMS를 돌려, 사람 박스가 의자 박스를 지우지 않게 한다.
- **NMS 없는 탐지기**: DETR 계열은 집합 예측으로 중복을 학습 단계에서 줄여 NMS 후처리를 없앤다(관련: [DETR](#detr-transformer-detector)).

## 그림으로 보기
```mermaid
flowchart TD
    A["후보 박스 + 점수"] --> B["점수 순 정렬"]
    B --> C["최고점 박스 선택 → 결과에 추가"]
    C --> D["IoU가 임계값 초과인 박스 제거"]
    D --> E{"남은 박스 있음?"}
    E -->|"예"| C
    E -->|"아니오"| F["최종 탐지 결과"]
```
```mermaid
flowchart LR
    N["NMS: 겹치면 삭제"] --> R1["붙은 물체 누락 위험"]
    S["Soft-NMS: 겹치면 점수 감소"] --> R2["물체 보존, 낮은 점수로 남음"]
```

## 예시
```python
import torch
from torchvision.ops import nms
boxes = torch.tensor([[10,10,50,50],[12,12,52,52],[100,100,140,140]], dtype=torch.float)
scores = torch.tensor([0.9, 0.8, 0.7])
keep = nms(boxes, scores, iou_threshold=0.5)  # tensor([0, 2])
```
첫 두 박스는 거의 겹치므로 0.8짜리가 제거되고 0번과 2번만 남는다. 매장 CCTV에서 사람 수를 셀 때 NMS 임계값이 낮으면 붙어 선 사람이 한 명으로 세어진다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NMS | 임계값 초과 박스를 삭제 |
| Soft-NMS | 삭제 대신 점수 감소 |
| [IoU](#iou-intersection-over-union) | NMS가 겹침을 재는 자(척도) |
| [mAP](#map-detection-metric) | NMS 이후 결과를 평가하는 지표 |

## 더 읽을거리
- [Soft-NMS 논문 (arXiv 1704.04503)](https://arxiv.org/abs/1704.04503) — NMS의 한계와 점수 감쇠 방식.
- [torchvision.ops.nms 문서](https://docs.pytorch.org/vision/stable/generated/torchvision.ops.nms.html) — 입력 형식과 동작.
