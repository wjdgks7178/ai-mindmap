# FID 점수

> FID(Fréchet Inception Distance)는 **생성 이미지 집합과 실제 이미지 집합의 Inception v3 특징 분포를 가우시안으로 근사해 그 사이 거리를 재는 지표**다. 낮을수록 실제 이미지와 분포가 가깝다.

## 쉽게 말하면
위조 그림 100장과 진품 그림 100장을 각각 **"화풍 통계표"** (평균 색감·붓질 변동)로 요약해 두 표가 얼마나 다른지 본다. 한 장 한 장 비교하지 않고 "전체 분위기"가 얼마나 닮았는지를 숫자로 낸다.

## 자세히
(Wikipedia "Fréchet inception distance"와 arXiv 1706.08500 초록 직접 읽음, 2026-12-12.)
- **제안**: 2017년 논문(TTUR, arXiv 1706.08500)이 GAN 평가용으로 도입해, **Inception Score보다 생성 이미지와 실제 이미지의 유사성을 더 잘 포착**한다고 주장.
- **계산**: 두 이미지 집합을 **ImageNet으로 학습한 Inception v3**(분류층 제거)에 통과시켜 마지막 풀링층 **2048차원** 활성값을 얻는다. 각 집합을 다변량 가우시안(평균 μ, 공분산 Σ)으로 근사하고 **2-Wasserstein 거리** `‖μ−μ′‖² + tr(Σ+Σ′−2(ΣΣ′)^½)`를 구한다.
- **해석**: **낮을수록 좋다**. 0이면 완벽한 모델. 기준 집합은 모델이 생성하려는 다양성을 포괄해야 한다(예: ImageNet, COCO-2014).
- **한계**: 유한 표본에서 기대값이 참값과 달라지는 **통계적 편향**(Chong·Forsyth), 참 분포와의 거리라서 도메인 적응·제로샷 설정에 부적합, 사람 판단과 대체로 일치하나 가끔 어긋남(픽셀화·패치 교환을 무작위 노이즈보다 좋게 평가한 사례, 적대적 노이즈로 값이 오를 수 있음).
- **쓰임**: [DiT](#dit)(FID 2.27), [점진적 증류](#progressive-distillation)(CIFAR-10 4단계 FID 3.0), [LCM](#latent-consistency-model) 같은 생성 모델 논문의 대표 지표다.

## 그림으로 보기
```mermaid
flowchart LR
  R["실제 이미지"] --> I1["Inception v3 특징 2048차원"]
  G["생성 이미지"] --> I2["Inception v3 특징 2048차원"]
  I1 --> S1["가우시안 μ, Σ"]
  I2 --> S2["가우시안 μ′, Σ′"]
  S1 --> D["Fréchet 거리 = FID"]
  S2 --> D
```
```mermaid
flowchart TD
  L["FID 낮음"] --> G1["분포가 실제와 가까움"]
  H["FID 높음"] --> G2["분포 차이 큼"]
```

## 예시
- 같은 모델의 단계 수별 FID를 재 [단계-품질 교환](#sampler-step-quality-tradeoff)을 정량화.
- 샘플 수(예: 5만 장)와 기준 데이터셋을 통일하지 않으면 점수를 직접 비교할 수 없다(일반 주의).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FID | 분포 간 거리(낮을수록 좋음) |
| Inception Score | 생성 이미지의 선명도·다양성(높을수록 좋음), 실제 이미지와 비교하지 않음 |
| CLIP Score | 텍스트와 이미지의 일치 정도 |
| 사람 평가 | 최종 판단(FID가 어긋날 수 있음) |

## 더 읽을거리
- [Fréchet inception distance — Wikipedia](https://en.wikipedia.org/wiki/Fr%C3%A9chet_inception_distance) — 공식·해석·한계, 직접 읽음.
- [GANs Trained by a TTUR (arXiv 1706.08500)](https://arxiv.org/abs/1706.08500) — FID 도입, 초록 직접 읽음.
