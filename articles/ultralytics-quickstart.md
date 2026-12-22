# Ultralytics 퀵스타트 실습

> `pip install -U ultralytics` 후 사전학습된 YOLO 가중치로 이미지 한 장에서 객체 탐지를 바로 돌려 보는 가장 빠른 실습.

## 쉽게 말하면
이미 훈련된 요리사를 데려와 재료(이미지)를 건네면 어떤 재료가 몇 개 있는지 바로 말해 주는 체험이다. 훈련은 필요 없다.

## 자세히
(Ultralytics 공식 문서 Quickstart 기준, 2026-12 확인)
- **설치**: `pip install -U ultralytics`. Python 3.8 이상, PyTorch 1.8 이상. Conda·Docker·Git clone·서버용 헤드리스(`ultralytics-opencv-headless`) 설치도 안내.
- **Python 추론**:
```python
from ultralytics import YOLO
model = YOLO("yolo26n.pt")
results = model("https://ultralytics.com/images/bus.jpg", save=True)
```
- **CLI**: `yolo predict model=yolo26n.pt source=https://ultralytics.com/images/bus.jpg`
- **결과**: `results` 객체에 박스·클래스·신뢰도가 들어 있고 `save=True`면 결과 이미지가 저장된다.
- **모델 이름**: 문서 예시는 `yolo26n.pt`(가장 작은 n 변형). 버전·변형은 계속 바뀌므로 문서의 현재 목록을 확인한다(해석).
- **라이선스**: AGPL-3.0 — 폐쇄형 상용 사용 전 [라이선스 확인](#yolo-license-considerations).

## 그림으로 보기
```mermaid
flowchart LR
    A["pip install ultralytics"] --> B["사전학습 가중치 로드"] --> C["이미지 입력"] --> D["박스·클래스·신뢰도"] --> E["저장·시각화"]
```
```mermaid
flowchart TD
    P["Python API: YOLO(...)"] --- Q["CLI: yolo predict ..."]
```

## 예시
```bash
pip install -U ultralytics
yolo predict model=yolo26n.pt source=./my_photo.jpg
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 추론(predict) | 사전학습 모델로 탐지 |
| 미세조정(train) | 내 데이터로 학습([절차](#custom-dataset-finetune-yolo)) |
| 라이선스 | 코드·가중치 사용 조건 |

## 더 읽을거리
- [Ultralytics Quickstart](https://docs.ultralytics.com/quickstart/) — 설치와 기본 사용.
