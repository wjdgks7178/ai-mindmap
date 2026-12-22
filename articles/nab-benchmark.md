# Numenta Anomaly Benchmark (NAB)

> 스트리밍 시계열의 실시간 이상 탐지 알고리즘을 비교하는 공개 벤치마크. 라벨된 이상 구간이 있는 58개 데이터 파일과 **조기 탐지를 보상하는 점수 체계**가 특징이다.

## 쉽게 말하면
화재 경보기 시험장이다. 불이 난 뒤 한참 지나서 울리면 의미가 없으니, 일찍 울릴수록 점수를 더 준다. 헛울림이 많아도 감점이다.

## 자세히
(numenta/NAB README 기준, v1.1)
- **데이터**: 실제와 인공 시계열 58개 파일, 이상 구간 라벨은 `combined_windows.json`. 라이선스 MIT.
- **점수**: 완벽한 탐지기 100, 아무것도 탐지하지 않는 null 탐지기 0으로 정규화. 자세한 창 정의와 조기 탐지 보상 방식은 위키·논문 참조(README에는 없음).
- **응용 프로필 3개**: Standard, Reward Low FP(오탐 감점 강조), Reward Low FN(미탐 감점 강조).
- **논문**: Ahmad 등(2017) Neurocomputing; 원 NAB 논문은 arXiv 1510.03336.
- **사용**: Keras 오토인코더 예제처럼 NAB 시계열을 학습·시험 데이터로 쓰기도 한다([Conv1D 오토인코더](#conv1d-autoencoder)).
- **비판(해석)**: 일부 라벨 품질과 점수 체계에 대한 후속 논의가 있다. 결론 전에 라벨을 직접 확인하는 것이 좋다.

## 그림으로 보기
```mermaid
flowchart LR
    S["스트림 데이터"] --> D["탐지기"] --> A["이상 점수·알림"] --> SC["NAB 점수 (조기·오탐 반영)"]
```
```mermaid
flowchart TD
    P["프로필"] --> P1["Standard"]
    P --> P2["Reward Low FP"]
    P --> P3["Reward Low FN"]
```

## 예시
서버 CPU 사용률 시계열에서 이상 구간 시작 직후에 알림을 내는 탐지기는, 구간 끝에 내는 탐지기보다 점수가 높다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NAB | 스트리밍 이상 탐지, 조기 탐지 보상 |
| [Monash 아카이브](#monash-benchmark) | 예측 벤치마크 |
| 일반 F1 | 시점 단위 정답률 |

## 더 읽을거리
- [numenta/NAB (GitHub)](https://github.com/numenta/NAB) — 데이터·점수·프로필.
- [Evaluating Real-time Anomaly Detection Algorithms (arXiv 1510.03336)](https://arxiv.org/abs/1510.03336) — 원 논문(README가 인용).
