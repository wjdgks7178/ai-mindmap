# 타일 분할 추론

> 큰 이미지를 겹치는 작은 조각(타일)으로 잘라 각 조각마다 객체 탐지를 돌리고 결과를 원본 좌표로 합쳐, 작은 물체를 놓치지 않게 하는 추론 기법. 대표 구현이 SAHI다.

## 쉽게 말하면
"월리를 찾아라" 그림을 한 번에 훑으면 작은 월리를 놓치지만, 그림을 칸으로 나눠 한 칸씩 확대해서 보면 찾는다. 탐지 모델도 큰 사진을 모델 입력 크기로 줄이면 작은 물체가 몇 픽셀로 뭉개져 사라진다. 잘라서 각 조각을 따로 보면 물체가 상대적으로 커진다. 대신 경계에 걸친 물체가 두 번 잡히므로 **합치기**가 필요하다.

## 자세히
(확인: SAHI 논문 초록(arXiv:2202.06934), SAHI GitHub README, 2026-12. 논문의 구체적 방법 절은 읽지 못했다.)
- **SAHI(Slicing Aided Hyper Inference)**: 작은 물체 탐지를 위한 "범용 슬라이싱 보조 추론·미세조정 파이프라인"이다. **어떤 탐지기에도 추가 학습 없이** 붙일 수 있다.
- **절차(README)**: ① 이미지를 **겹치는 타일**로 자른다 ② 타일마다 모델을 돌린다 ③ 결과를 전체 이미지 좌표로 되돌려 병합한다. 슬라이스 크기 `slice_height`·`slice_width`(예시 512×512), 겹침 비율 `overlap_height_ratio`·`overlap_width_ratio`(예시 0.2). 경계 중복은 후처리 병합(GREEDYNMM, NMM, NMS, LSNMS)으로 처리한다([NMS](#non-maximum-suppression)).
- **성과(논문 초록, 저자 보고)**: 추론만 적용해도 AP가 FCOS +6.8%, VFNet +5.1%, TOOD +5.3%(최대). **슬라이싱 보조 미세조정**을 더한 누적 이득은 FCOS +12.7%, VFNet +13.4%, TOOD +14.5%. 항공 영상 데이터셋 VisDrone·xView에서 평가했다. Detectron2, MMDetection, YOLOv5와 통합된다.
- **지원 모델(README)**: `model_type`으로 ultralytics(YOLO26, YOLO11), roboflow(RF-DETR), huggingface(RT-DETR v2, GroundingDINO), mmdet, detectron2, torchvision 등을 선택한다.
- **사용(README 흐름)**: `AutoDetectionModel.from_pretrained()`로 모델 로드 → `get_sliced_prediction()`에 이미지·슬라이스·겹침 설정 → `export_visuals()`나 `to_coco_predictions()`로 결과. CLI는 `sahi predict --slice_height ... --slice_width ...`. 설치는 `pip install sahi`에 프레임워크 extra를 더한다.
- **비용·한계(해석)**: 타일 수만큼 추론 횟수가 늘어 느려진다. 타일보다 큰 물체는 잘려서 못 잡을 수 있어 전체 이미지 표준 추론과 함께 쓰는 것이 흔하다(README는 표준 추론도 지원한다고 한다). 겹침 비율이 클수록 경계 누락은 줄지만 비용이 는다.
- **[IoU 민감도](#iou-small-object-sensitivity)와의 관계**: 작은 물체는 몇 픽셀 차이로 IoU가 크게 흔들리므로 타일로 확대해 탐지하면 위치 정밀도에도 도움이 될 수 있다(해석).

## 그림으로 보기
```mermaid
flowchart LR
  I["큰 이미지"] --> S["겹치는 타일로 분할"]
  S --> D["타일마다 탐지"]
  D --> M["좌표 복원 + 병합(NMS 계열)"]
  M --> O["전체 이미지의 탐지 결과"]
```
```mermaid
flowchart TD
  P["파라미터"] --> P1["타일 크기 예 512×512"]
  P --> P2["겹침 비율 예 0.2"]
  P --> P3["병합 방식 GREEDYNMM·NMS 등"]
```

## 예시
드론이 찍은 4,000×3,000 사진에서 멀리 있는 사람은 20픽셀 정도다. 모델 입력 크기로 줄이면 사라지지만, 512×512 타일(겹침 20%)로 나눠 돌리면 잡힌다. 경계에 걸친 사람은 두 타일에서 모두 잡히므로 병합 단계에서 하나로 합친다(일반적 사용 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 타일 분할 추론(SAHI) | 큰 이미지를 잘라 작은 물체를 잡음 |
| 표준 추론 | 이미지 전체를 한 번에. 빠르지만 작은 물체에 약함 |
| [NMS](#non-maximum-suppression) | 겹치는 박스 중복 제거. 병합에 쓰임 |
| 이미지 확대(리사이즈) | 전체를 키움. 메모리·비용이 큼 |

## 더 읽을거리
- [Slicing Aided Hyper Inference (arXiv:2202.06934)](https://arxiv.org/abs/2202.06934) — 초록과 AP 향상(직접 읽음).
- [obss/sahi (GitHub)](https://github.com/obss/sahi) — 사용법·파라미터·지원 모델(직접 읽음).
