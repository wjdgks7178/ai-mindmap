# CIFAR-10-C

> CIFAR-10-C는 작은 이미지(CIFAR-10 테스트 세트)에 ImageNet-C와 같은 종류의 손상을 입힌 **견고성 벤치마크**다. 큰 ImageNet-C보다 훨씬 빨리 돌려 볼 수 있어 아이디어 점검에 쓴다.

## 쉽게 말하면
실물 크기의 자동차 충돌 시험은 비싸고 오래 걸리니, 먼저 축소 모형으로 빠르게 시험해 보는 것과 같다. CIFAR-10-C는 견고성 실험의 축소 모형이다.

## 자세히
(Hendrycks & Dietterich, arXiv 1903.12261의 3절 말미와 부록 B, 그리고 저자 저장소 `hendrycks/robustness`의 README를 직접 읽었다. CIFAR-10-C의 정확한 손상 목록·크기·클래스 수는 README에 적혀 있지 않아 CIFAR-10의 일반 사양(10클래스, 32×32)은 이 문서의 배경 설명이다.)
- **논문의 언급(3절)**: 벤치마크는 ImageNet-C 이미지를 테스트에 쓰되 그 위에서 학습하지 말라고 하며, "추가 실험을 위해" 각 범주에 검증 손상을 하나씩 만들고 **CIFAR-10-C, Tiny ImageNet-C, ImageNet 64×64-C, Inception 크기 판**을 제공한다고 적는다. ImageNet-C 자체는 **75개 손상**(15종×5단계)이다.
- **저장소 설명(README)**: Tiny ImageNet-C는 **200클래스·64×64**, ImageNet-C는 1000클래스·표준 크기. "**더 빠른 실험**을 위해 CIFAR-10-C와 CIFAR-100-C가 있다." 또한 **JPEG로 저장된 파일로 평가**하는 것이 메모리 안에서 손상을 계산하는 것보다 **강력히 선호**되는데, 평가가 결정적이고 일관되게 하기 위해서다.
- **ImageNet-P 쪽**: CIFAR-10-P, CIFAR-100-P도 저장소에 있다.
- **쓰는 법(제안)**: ① 새 증강·정규화 아이디어를 CIFAR-10-C에서 먼저 시험 ② 유망하면 Tiny ImageNet-C, 마지막에 ImageNet-C로 확인 ③ 소규모 데이터에서의 개선이 대규모에서 유지되는지는 보장되지 않으므로 반드시 확인. 소규모 결과를 대규모에 일반화하는 것에 대한 근거는 읽은 출처에 없다.
- **주의**: 본 손상으로 학습하면 점수가 부풀려지므로 학습 여부를 명시한다([변형 학습 여부 명시](#corruption-training-disclosure)).

## 그림으로 보기
```mermaid
flowchart LR
  A["아이디어"] --> B["CIFAR-10-C: 가장 빠름"]
  B --> C["Tiny ImageNet-C: 200클래스 64×64"]
  C --> D["ImageNet-C: 1000클래스 표준 크기"]
```
```mermaid
flowchart TD
  F["평가 방식"] --> F1["JPEG 파일로 평가: 결정적·일관적"]
  F --> F2["메모리에서 손상 계산: 비권장"]
```

## 예시
- 새 데이터 증강 기법을 시험하는 연구자: CIFAR-10-C에서 몇 분~수 시간 안에 mCE 변화를 보고, 효과가 있을 때만 ImageNet-C로 올려 비용을 아낀다.
- 교육 소재: 작은 데이터로 먼저 시험하는 "프로토타입 → 본 실험" 원칙을 설명하는 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CIFAR-10-C | 작은 이미지용 빠른 견고성 벤치마크 |
| [ImageNet-C·ImageNet-P](#imagenet-c-p) | 표준 크기 대규모 벤치마크 |
| [스페클 노이즈](#speckle-noise) | 검증용 손상 |
| [mCE 지표](#mce-metric) | 이 벤치마크들의 정규화 점수 |

## 더 읽을거리
- [hendrycks/robustness (GitHub)](https://github.com/hendrycks/robustness) — CIFAR-10-C 링크와 평가 권고(README 직접 읽음).
- [Benchmarking Neural Network Robustness to Common Corruptions and Perturbations (arXiv 1903.12261)](https://arxiv.org/abs/1903.12261) — 벤치마크 판 소개(원문 직접 읽음).
