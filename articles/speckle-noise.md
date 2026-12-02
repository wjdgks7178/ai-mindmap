# 스페클 노이즈

> 스페클 노이즈(speckle noise)는 **원래 픽셀이 밝을수록 더해지는 노이즈도 커지는** 가산 노이즈다. ImageNet-C에서는 15개 본 손상에 포함되지 않고, 본 손상에 과적합하지 않았는지 확인하는 **검증용 손상**(노이즈 범주) 역할을 한다.

## 쉽게 말하면
어두운 방에서 찍은 사진의 노이즈는 균일하게 낀다(가우시안). 스페클은 밝은 곳일수록 지글거림이 심한 노이즈라서, 같은 노이즈 시험이라도 성질이 조금 다르다. 같은 과목의 모의고사 말고, 형식이 약간 다른 "새 문제"로 진짜 실력을 확인하는 것과 같다.

## 자세히
(Hendrycks & Dietterich, 「Benchmarking Neural Network Robustness to Common Corruptions and Perturbations」(arXiv 1903.12261) 부록 B "Extra ImageNet-C Corruptions"와 부록 C의 AlexNet 정규화 값을 PDF 원문 텍스트로 직접 읽었다.)
- **정의(논문)**: speckle noise는 **픽셀에 더해지는 노이즈가 원래 픽셀 강도가 클수록 커지는 가산 노이즈**다.
- **왜 따로 있나(논문)**: ImageNet-C 본 손상(15종)을 **직접 학습해 맞추면** 모델의 견고성을 과대평가하게 된다. 그래서 노이즈·흐림·날씨·디지털 **4범주마다 검증용 손상 1종**을 제공한다. 노이즈 범주는 **speckle noise**, 흐림은 Gaussian blur, 날씨는 spatter, 디지털은 saturate다. 모델을 검증·실험할 때 쓰고 본 벤치마크 점수와 구분한다.
- **본 노이즈 손상과의 구별(논문)**: 본 손상은 Gaussian noise(저조도), shot noise(빛의 이산성에서 오는 전자 노이즈), impulse noise(소금·후추 노이즈의 컬러판, 비트 오류)다. 스페클은 이들과 노이즈의 통계적 성질이 다르다.
- **정규화 값(논문 부록 C)**: mCE 계산용 AlexNet 5단계 오류 합이 Gaussian Noise 88.6%, Shot 89.4%, Impulse 92.3%이고 검증용 Speckle Noise는 84.5%다. 값은 5단계 오류율의 합 기준이며(부록 표 표기를 따른 값) 이 수치를 해석해 mCE에 직접 쓰는 방법은 [mCE 지표](#mce-metric)를 보라.
- **쓰임(제안)**: 노이즈 증강으로 학습한 모델이 본 손상만 잘 맞히는지, 새로운 노이즈에도 일반화하는지 확인하는 데 쓴다. 본 손상 점수와 검증 손상 점수의 차이가 크면 과적합을 의심한다.

## 그림으로 보기
```mermaid
flowchart LR
  P["픽셀 밝기 ↑"] --> N["더해지는 노이즈 ↑"]
  N --> S["스페클 노이즈"]
```
```mermaid
flowchart TD
  C["ImageNet-C"] --> M["본 손상 15종"]
  C --> V["검증용 4종: speckle · gaussian blur · spatter · saturate"]
  V --> O["과적합 점검"]
```

## 예시
- 노이즈 증강으로 학습한 분류기가 Gaussian noise에서 좋은 점수를 얻었다면, 스페클 노이즈 점수를 따로 확인해 증강 방식이 특정 노이즈에만 맞춰졌는지 본다.
- 교육 소재: 같은 사진에 노이즈를 두 방식으로 넣어 비교해 "노이즈에도 종류가 있다"를 보여 주기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스페클 노이즈 | 밝은 픽셀일수록 노이즈가 큼, 검증용 |
| Gaussian noise | 픽셀 밝기와 무관한 가우시안 노이즈, 본 손상 |
| Shot noise | 빛의 이산성에서 오는 전자 노이즈, 본 손상 |
| [ImageNet-C·ImageNet-P](#imagenet-c-p) | 벤치마크 전체 소개 |

## 더 읽을거리
- [Benchmarking Neural Network Robustness to Common Corruptions and Perturbations (arXiv 1903.12261)](https://arxiv.org/abs/1903.12261) — 부록 B의 검증용 손상 설명(원문 직접 읽음).
