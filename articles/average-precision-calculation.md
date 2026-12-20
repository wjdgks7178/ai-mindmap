# 평균 정밀도(AP) 계산 과정

> AP는 탐지 결과를 신뢰도 순으로 늘어놓고 정밀도-재현율 곡선을 그린 뒤 그 아래 면적을 한 숫자로 요약한 값이다. 클래스별 AP를 평균하면 mAP.

## 쉽게 말하면
시험 답안을 "자신 있는 순"으로 제출한다고 하자. 앞에서부터 맞힌 개수를 세며 "지금까지 낸 것 중 맞은 비율(정밀도)"과 "전체 정답 중 찾은 비율(재현율)"을 기록한다. 자신 있는 것부터 정확히 맞히는 모델일수록 그래프 아래 면적이 커진다.

## 자세히
(rafaelpadilla/Object-Detection-Metrics 설명 기준)
1. **TP/FP 판정**: 예측의 IoU가 임계값 이상이면 TP, 아니면 FP. 한 정답에 여러 예측이 겹치면 IoU가 가장 높은 하나만 TP이고 나머지는 FP(PASCAL VOC 규칙).
2. **신뢰도 순 정렬** 후 TP·FP를 누적.
3. **정밀도 = 누적 TP / (누적 TP + 누적 FP)**, **재현율 = 누적 TP / 전체 정답 수**(분모 고정). 예시는 정답 15개이고 2번째 예측까지 보면 정밀도 1/2=0.5, 재현율 1/15≈0.066.
4. **곡선 보간**으로 면적 계산(자세한 방식은 [VOC 보간](#interpolated-ap-voc)). 예시에서 11점 보간 약 26.84%, 전점 보간 약 24.56%로 방식에 따라 값이 달라진다.
- **mAP**: 클래스별 AP의 평균. COCO는 이를 그냥 AP라고 부르고 여러 IoU 임계값 평균을 헤드라인으로 쓴다(Hugging Face 블로그).
- **IoU 임계값**이 바뀌면 TP/FP 판정이 달라지므로 AP도 달라진다(→ [IoU 임계값 고르기](#iou-threshold-choice)).

## 그림으로 보기
```mermaid
flowchart LR
    P["예측들 + 신뢰도"] --> S["신뢰도 순 정렬"]
    S --> M["IoU 임계값으로 TP/FP 판정"]
    M --> C["누적 TP·FP → 정밀도·재현율"]
    C --> R["PR 곡선 (보간)"]
    R --> A["곡선 아래 면적 = AP"]
```
```mermaid
flowchart TD
    AP1["클래스 A의 AP"] --> MAP["평균 = mAP"]
    AP2["클래스 B의 AP"] --> MAP
    AP3["클래스 C의 AP"] --> MAP
```

## 예시
예측 4개를 신뢰도 순으로 보니 TP, FP, TP, TP이고 정답이 3개라면 단계별 (재현율, 정밀도)는 (1/3, 1), (1/3, 1/2), (2/3, 2/3), (1, 3/4). 이 점들을 보간해 면적을 구하면 AP다. 직접 계산해 보면 구조가 이해된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정밀도 | 낸 것 중 맞은 비율 |
| 재현율 | 정답 중 찾은 비율 |
| AP | 한 클래스의 PR 곡선 면적 |
| mAP | AP의 클래스 평균 ([mAP](#map-detection-metric)) |

## 더 읽을거리
- [Object-Detection-Metrics (rafaelpadilla)](https://github.com/rafaelpadilla/Object-Detection-Metrics) — 단계별 계산 예제.
- [Hugging Face: Object Detection Leaderboard](https://huggingface.co/blog/object-detection-leaderboard) — AP·AR 변형 정리.
