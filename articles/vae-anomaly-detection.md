# VAE 이상 탐지

> **정상 데이터로만** 학습한 VAE(또는 오토인코더)가 새 입력을 얼마나 잘 복원·설명하는지 점수로 매겨, 점수가 나쁜 입력을 이상으로 판정하는 방법. 라벨 없는 비지도 이상 탐지의 대표 기법이다.

## 쉽게 말하면
평생 사과만 그려 온 화가에게 사과를 보여 주면 똑같이 그린다. 그러나 전기톱을 보여 주면 그림이 엉망이 된다. 이 "엉망의 정도"를 재면 낯선 물건(이상)을 알아챌 수 있다.

## 자세히
- **기본 원리(TensorFlow 튜토리얼 ECG5000 예)**: 정상 심전도로만 오토인코더를 훈련 → 모든 데이터를 복원 → 복원 오차가 임계값을 넘으면 이상. 임계값은 훈련 정상 데이터 오차의 **평균 + 표준편차 1개**(0.0324). 결과 정확도 0.943, 정밀도 0.992, 재현율 0.905(튜토리얼 로그). 임계값을 조절해 정밀도·재현율을 맞바꾼다.
- **VAE의 차이**: An & Cho(2015, SNU 기술보고서 SNUDM-TR-2015-03)는 VAE의 **복원 확률(reconstruction probability)**로 점수를 매긴다. 변동성을 반영해 단순 복원 오차보다 이론적 근거가 탄탄하다고 주장하며 오토인코더·PCA 기반 방법과 비교했다(원문 PDF는 열람 실패 — 검색 요약 기반).
- **점수의 종류(apxml 강의 요약)**: 복원 오차, 잠재 공간 신호(KL, 마할라노비스 거리, 밀도 추정), ELBO, 복원 오차+KL 가중 합(가중치 튜닝 필요).
- **임계값 정하기**: 정상 보류 데이터 점수의 95·99번째 백분위수, 정상 점수에 분포(가우시안·극단값)를 맞춰 목표 오탐률로 설정, 라벨 이상치가 있으면 F1 기준 최적화.
- **함정**: 유연한 디코더는 단순한 분포 밖(OOD) 샘플에도 높은 우도를 줄 수 있어 우도만 믿으면 위험. "정상"의 정의는 훈련 데이터에 전적으로 의존하므로 오염되면 성능이 떨어진다. 모델이 너무 표현력이 좋으면 이상까지 잘 복원하고, 너무 약하면 정상도 틀린다. 잠재가 무의미해지는 posterior collapse, 정상 매니폴드 안의 미묘한 이상은 놓치기 쉽다.
- **비전 사례(arXiv 2408.13561)**: ResNet18 VAE, VAE-GRF, ViT-VAE를 MVTec AD(15클래스 5,354장)와 MiAD에서 ROC AUC로 비교. ViT-VAE가 MVTec 비텍스처에서 강했고 MiAD에선 차이가 작았다(저자 보고, 자원 제약으로 결과 직접 비교는 주의).

## 그림으로 보기
```mermaid
flowchart LR
    N["정상 데이터만"] --> T["VAE 학습"]
    T --> M["정상 모델"]
    X["새 입력"] --> M
    M --> S["이상 점수<br/>복원 오차·복원 확률"]
    S --> C{"임계값 초과?"}
    C -->|예| A["이상"]
    C -->|아니오| O["정상"]
```

## 예시
```python
threshold = np.mean(train_loss) + np.std(train_loss)
is_anomaly = reconstruction_error(x) > threshold
```
제조 라인 검사: 양품 사진만으로 학습하고 스크래치·오염이 있는 제품을 복원 오차 지도로 잡아낸다. 서버 지표·심전도·결제 이상 탐지에도 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 복원 오차 | 입력과 복원의 차이(가장 단순) |
| 복원 확률 | 변동성까지 반영한 확률적 점수(VAE) |
| [오토인코더](#autoencoder) | 점 잠재 표현, 같은 오차 기법 사용 |
| 지도 이상 분류 | 라벨된 이상 예시가 필요 |

## 더 읽을거리
- [TensorFlow: Intro to Autoencoders (이상 탐지 예제)](https://www.tensorflow.org/tutorials/generative/autoencoder) — ECG5000, 임계값(열어서 읽음)
- [VAEs for Anomaly Detection (apxml)](https://apxml.com/courses/vae-representation-learning/chapter-7-advanced-vae-topics-extensions/vaes-anomaly-detection) — 점수·임계값·함정(열어서 읽음)
- [Variational Autoencoder for Anomaly Detection: A Comparative Study (arXiv 2408.13561)](https://arxiv.org/html/2408.13561v1) — 비전 비교(열어서 읽음)
- [An & Cho 2015, SNU TR](http://dm.snu.ac.kr/static/docs/TR/SNUDM-TR-2015-03.pdf) — 서버 오류로 원문 미열람
