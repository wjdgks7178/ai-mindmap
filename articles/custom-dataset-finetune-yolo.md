# 커스텀 데이터로 YOLO 미세조정

> 사전학습된 YOLO 가중치에서 시작해 **내 이미지·라벨(YOLO 형식)과 데이터셋 YAML**로 학습시키는 절차.

## 쉽게 말하면
이미 사물을 잘 보는 사람에게 "우리 공장 불량 유형"만 추가로 가르치는 속성 교육이다. 처음부터 키우는 것보다 빠르고 데이터도 적게 든다.

## 자세히
(Ultralytics 문서 Train·Datasets 페이지 기준)
1. **라벨 형식**: 이미지마다 같은 이름의 `*.txt`. 객체 1개당 한 줄 `class x_center y_center width height`. 클래스 id는 0부터, 좌표는 0~1로 정규화(픽셀 좌표는 너비·높이로 나눈다). 객체가 없는 이미지는 라벨 파일이 필요 없다.
2. **데이터셋 YAML**: `path`(루트), `train`, `val`(선택 `test`), `names`(id→이름). 예:
```yaml
path: /path/to/dataset
train: images/train
val: images/val
names:
  0: person
  1: car
```
3. **학습**:
```python
from ultralytics import YOLO
model = YOLO("yolo26n.pt")
model.train(data="my_dataset.yaml", epochs=100, imgsz=640, batch=16)
```
4. **주요 인자**: `epochs` 기본 100(먼저 1로 환경 점검), `imgsz` 기본 640, `batch` 기본 16(메모리 부족 시 batch를 먼저 낮춤).
5. **결과**: `runs/detect/train/`에 저장, 최고 가중치는 `weights/best.pt`.
6. **점검**: YAML 경로와 클래스 id가 맞는지, `train_batch*.jpg` 미리보기에서 라벨이 객체와 맞는지 확인.
- 라벨링은 CVAT·Roboflow 같은 도구를 쓴다(일반 지식, 해석).

## 그림으로 보기
```mermaid
flowchart LR
    A["이미지 수집"] --> B["라벨링 (YOLO txt)"] --> C["dataset.yaml 작성"] --> D["model.train"] --> E["best.pt 검증·배포"]
```
```mermaid
flowchart TD
    L["class x_center y_center w h (0~1)"]
```

## 예시
```bash
yolo train model=yolo26n.pt data=my_dataset.yaml epochs=100 imgsz=640 batch=16
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 미세조정 | 사전학습에서 시작 |
| 처음부터 학습 | 큰 데이터 필요 |
| [퀵스타트 추론](#ultralytics-quickstart) | 학습 없이 사용 |

## 더 읽을거리
- [Ultralytics Train mode](https://docs.ultralytics.com/modes/train/) — 학습 예제.
- [Ultralytics Detection datasets](https://docs.ultralytics.com/datasets/detect/) — 라벨·YAML 형식.
