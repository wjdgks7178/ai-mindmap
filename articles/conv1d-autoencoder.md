# Conv1D 오토인코더

> 1차원 합성곱(Conv1D)으로 시계열 윈도를 압축했다 복원하는 오토인코더. 지역 패턴(모양)을 잘 잡고 파라미터가 적어 이상 탐지에 많이 쓰인다.

## 쉽게 말하면
도장을 시계열 위로 밀면서 "이런 모양이 나오나?"를 훑는 것이 합성곱이다. 그렇게 모양을 요약했다가(인코더) 다시 펼치면(디코더) 평소 모양은 잘 복원되고, 낯선 모양은 복원이 틀어진다.

## 자세히
(Keras 시계열 이상 탐지 예제 기준)
- **구조(총 9,505 파라미터)**: Conv1D(32, 커널 7, stride 2, ReLU) → Dropout 0.2 → Conv1D(16, 7, stride 2) → Conv1DTranspose(16, 7, stride 2) → Dropout 0.2 → Conv1DTranspose(32, 7, stride 2) → Conv1DTranspose(1, 7). 출력 길이 288 → 144 → 72 → 144 → 288.
- **학습**: 입력 = 목표(자기 복원). Adam(lr 0.001), MSE 손실, 배치 128, 최대 50 에폭, 검증 10%, early stopping(patience 5) — 약 19 에폭에서 종료.
- **입력**: 길이 288(하루, 5분 간격) 윈도, 학습 평균·표준편차로 정규화.
- **장점**: 순환망보다 학습이 빠르고 병렬화 쉽다. **한계(해석)**: 정상만으로 학습해야 하고, 학습 데이터에 이상이 섞이면 이상도 복원하게 된다.
- 임계값 설정은 [복원 오차 임계값](#reconstruction-error-threshold).

## 그림으로 보기
```mermaid
flowchart LR
    I["288점 윈도"] --> C1["Conv1D 32"] --> C2["Conv1D 16 (72)"] --> T1["ConvTranspose 16"] --> T2["ConvTranspose 32"] --> O["복원 288점"]
```
```mermaid
flowchart TD
    A["입력 ≈ 복원"] --> B["정상"]
    C["입력 ≠ 복원"] --> D["이상"]
```

## 예시
```python
model = keras.Sequential([
  layers.Input((288,1)),
  layers.Conv1D(32,7,strides=2,padding="same",activation="relu"),
  layers.Dropout(0.2),
  layers.Conv1D(16,7,strides=2,padding="same",activation="relu"),
  layers.Conv1DTranspose(16,7,strides=2,padding="same",activation="relu"),
  layers.Dropout(0.2),
  layers.Conv1DTranspose(32,7,strides=2,padding="same",activation="relu"),
  layers.Conv1DTranspose(1,7,padding="same")])
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Conv1D 오토인코더 | 합성곱으로 압축·복원 |
| LSTM 오토인코더 | 순환망, 순서 의존 모델링 |
| [NAB 벤치마크](#nab-benchmark) | 평가용 데이터 |

## 더 읽을거리
- [Keras: Timeseries anomaly detection using an Autoencoder](https://keras.io/examples/timeseries/timeseries_anomaly_detection/) — 구조와 학습.
