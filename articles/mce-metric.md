# mCE 지표

> mCE(mean Corruption Error)는 이미지 분류기가 15가지 손상(노이즈·흐림·안개 등)×5단계 강도에서 낸 **오류율을 AlexNet의 오류율로 나눠 정규화한 뒤 평균한 견고성 점수**다. ImageNet-C 논문(Hendrycks & Dietterich, ICLR 2019)이 제안했다.

## 쉽게 말하면
시험 난이도가 과목마다 다르면 점수를 그냥 평균 내기 불공평하다. 그래서 "기준 학생(AlexNet)이 그 과목에서 얼마나 틀렸는지"로 나눠서, "기준 학생 대비 얼마나 더 틀렸나"로 맞춘 뒤 평균을 낸다. mCE가 낮을수록 손상에 강하다.

## 자세히
(Hendrycks & Dietterich, 「Benchmarking Neural Network Robustness to Common Corruptions and Perturbations」(arXiv 1903.12261) 4절 "Metrics"와 5.1절을 PDF 원문 텍스트로 직접 읽었다.)
- **Corruption Error(논문 식)**: 손상 종류 c에 대해 CE_c = Σ_{s=1..5} E_{s,c} / Σ_{s=1..5} E^{AlexNet}_{s,c}. E_{s,c}는 강도 s에서의 top-1 오류율. 즉 5단계 오류율의 합을 **AlexNet의 같은 값으로 나눈다**. 논문은 "기준은 아무 모델이어도 된다(오류율이 100%인 기준이면 단순 평균)"고 한다.
- **mCE**: 15개 손상(Gaussian Noise, Shot Noise, Impulse Noise, Defocus Blur, Glass Blur, Motion Blur, Zoom Blur, Snow, Frost, Fog, Brightness, Contrast, Elastic, Pixelate, JPEG)의 CE를 평균. 안개가 밝기 변화보다 분류를 더 방해하는 등 손상마다 난이도가 달라 정규화한다.
- **Relative mCE(논문)**: Relative CE_c = Σ_s (E_{s,c} − E_clean) / Σ_s (E^{AlexNet}_{s,c} − E^{AlexNet}_{clean}). 깨끗한 입력 대비 **얼마나 더 나빠지는지(하락 폭)** 를 보는 지표다.
- **둘이 다른 이유(논문)**: 깨끗한 데이터에서 오류가 낮은 분류기가 손상에서 오류가 급증하면 mCE와 정상 오류 사이 격차가 크다. 반대로 손상에서 완만하게 무너지는 분류기가 mCE는 더 클 수도 있다.
- **실측치(논문 5.1절)**: ResNet-50 mCE 76.7%, 상대 mCE 105.0%. DenseNet-121 mCE 73.4%, 상대 92.8%. ResNeXt-50 mCE 68.2%. 아키텍처가 좋아질수록 mCE는 낮아지지만 상대 mCE는 AlexNet보다 나쁜 모델도 많아, **견고성 향상의 많은 부분이 정확도 향상으로 설명된다**고 논문은 본다. 이는 [견고성과 정확도의 분리](#robustness-vs-accuracy-gap)의 근거다.
- **관련 지표**: ImageNet-P의 mFR(flip rate)·mT5D(순위 거리)는 연속 프레임에서의 예측 안정성을 잰다. → [ImageNet-P 섭동 시퀀스](#imagenet-p-perturbation)

## 그림으로 보기
```mermaid
flowchart LR
  A["손상 c, 강도 1~5"] --> B["모델 오류율 합"]
  A --> C["AlexNet 오류율 합"]
  B --> D["CE_c = 나눗셈"]
  C --> D
  D --> E["15개 손상 평균 = mCE"]
```
```mermaid
flowchart TD
  M["mCE"] --> Q1["절대 견고성: AlexNet 대비 오류"]
  R["Relative mCE"] --> Q2["깨끗한 입력 대비 하락 폭"]
```

## 예시
- ResNet-50(mCE 76.7%)을 ResNeXt-50(68.2%)으로 바꾸면 손상 하에서 더 낫지만, 정확도도 같이 올랐으므로 견고성이 따로 좋아졌다고 단정할 수 없다(상대 mCE 확인).
- 교육 소재: 과목별 난이도가 다른 점수를 기준 학생으로 나눠 비교하는 계산을 엑셀로 체험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| mCE | AlexNet 대비 정규화한 손상 오류 평균 |
| Relative mCE | 깨끗한 입력 대비 하락 폭 |
| [ImageNet-P 섭동 시퀀스](#imagenet-p-perturbation) | 프레임 간 예측 뒤집힘(mFR) |
| [견고성과 정확도의 분리](#robustness-vs-accuracy-gap) | mCE 개선이 정확도에서 온 것인지 구분 |

## 더 읽을거리
- [Benchmarking Neural Network Robustness to Common Corruptions and Perturbations (arXiv 1903.12261)](https://arxiv.org/abs/1903.12261) — mCE·Relative mCE 정의와 실험(원문 직접 읽음).
