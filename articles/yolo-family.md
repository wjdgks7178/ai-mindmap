# YOLO 계열

> 이미지를 한 번만 훑어(You Only Look Once) 박스와 클래스를 한꺼번에 예측하는 실시간 물체 탐지기 시리즈. 2015년 원조 이후 여러 연구팀이 버전을 이어 가며 속도와 정확도를 개선하고 있다.

## 쉽게 말하면
기존 탐지기가 "후보를 먼저 뽑고 그다음 확인"하는 두 단계 검문소라면, YOLO는 한 번의 눈길로 사진 전체를 보고 "여기 사람, 저기 자동차"를 즉시 말하는 경비원이다. 빠르다는 것이 최대 장점이다.

## 자세히
- **원조 YOLO**(Redmon 외, arXiv 1506.02640, 2015): 탐지를 하나의 **회귀 문제**로 정식화. 입력 이미지를 S×S 격자로 나누고 각 격자가 B개의 박스(B=2)와 클래스 확률을 예측한다. PASCAL VOC는 20개 클래스라 최종 출력이 **7×7×30 텐서**(S=7, B×5+C = 2×5+20). 구조는 합성곱 24층 + 완전연결 2층. 기본 모델은 **45 fps**, 작은 Fast YOLO는 **155 fps**에서 다른 실시간 탐지기의 약 2배 mAP(논문: Fast YOLO 52.7% mAP). Fast R-CNN보다 위치 오차는 많지만 배경 오탐은 적다. 논문은 여러 격자가 같은 물체를 중복 탐지할 수 있어 [NMS](#non-max-suppression)로 고치며, R-CNN·DPM만큼 성능에 결정적이진 않지만 mAP를 소폭 올린다고 적는다(정확한 증가 폭은 PDF 텍스트 추출에서 깨져 확인하지 못했다).
- **버전 지도**(Ultralytics 모델 문서 기준): YOLOv3·v5(레거시), v4(구조 참고만, 패키지 미지원), v6(Meituan 구조), v7(추론만), **v8**(탐지·분할·분류·포즈·OBB), v9(Programmable Gradient Information), **v10**(Tsinghua의 NMS-free 탐지 연구), **YOLO11**(안정적 프로덕션용, 다섯 작업 모두 사전학습 체크포인트), YOLO12(어텐션 중심 커뮤니티 릴리스, 사전학습은 탐지만), **YOLO26**(신규 프로젝트용 최신, 선택적 NMS-free 추론), YOLO27(미리보기). 버전 번호는 서로 다른 팀이 이어 붙여 공식 계보가 아니다(해석).
- **주의**: 이 문서의 버전 정보는 Ultralytics 문서 시점(2026-12-20 열람) 기준이며 빠르게 바뀐다. 라이선스(예: AGPL 등)는 이번에 확인하지 않았으니 상용 사용 전 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
    I["입력 이미지"] --> G["S×S 격자"]
    G --> N["한 번의 신경망 통과"]
    N --> O["격자별 박스 + 클래스 확률"]
    O --> R["(후처리) 최종 탐지"]
```
```mermaid
flowchart TD
    V1["2015 YOLO: 7×7×30, 45fps"] --> V8["YOLOv8: 5개 작업 지원"]
    V8 --> V10["v10: NMS-free 연구"]
    V8 --> V11["YOLO11: 안정 프로덕션"]
    V11 --> V26["YOLO26: 최신"]
```

## 예시
```python
from ultralytics import YOLO
model = YOLO("yolo11n.pt")          # 가장 작은 모델
results = model("factory.jpg")      # 탐지 실행
results[0].show()
```
공장 컨베이어에서 초당 수십 장의 사진에서 제품 개수를 세는 과제에 쓴다. 직접 라벨링한 데이터로 미세조정(`model.train(data="data.yaml")`)해서 정확도를 올린다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| YOLO 계열 | 1단계, 빠름, 실시간 |
| Faster R-CNN | 2단계, 느리지만 정밀한 경우가 있음 |
| [DETR](#detr-transformer-detector) | 집합 예측, NMS 불필요 |
| [1단계 vs 2단계](#one-stage-vs-two-stage-detector) | 이 계열이 속한 분류 |

## 더 읽을거리
- [You Only Look Once (arXiv 1506.02640)](https://arxiv.org/abs/1506.02640) — 원조 논문.
- [Ultralytics 모델 목록](https://docs.ultralytics.com/models/) — 버전별 지원 작업.
