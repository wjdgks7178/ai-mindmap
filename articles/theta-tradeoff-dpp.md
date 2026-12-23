# DPP의 θ 조절

> 기본 DPP에는 "관련도 vs 다양성" 다이얼이 없다. 탐욕 MAP 논문(Chen 외, 2018)은 로그확률을 θ·(관련도 합) + (1−θ)·log det(S)로 바꿔 θ∈[0,1]로 균형을 조절하게 했다.

## 쉽게 말하면
믹서 두 채널의 볼륨 손잡이다. θ=1이면 관련도 채널만 켜져 가장 점수 높은 것만 나오고, θ=0이면 다양성 채널만 켜져 서로 가장 다른 것만 나온다. 중간 어딘가가 보통 가장 좋다.

## 자세히
arXiv 1709.05135 본문(PDF 텍스트)에서 확인.
- **출발점**: 커널을 L = Diag(r)·S·Diag(r)로 쓰면 log det(L_R) = Σ log(r_i²) + log det(S_R). 앞은 관련도, 뒤는 다양성(표현 벡터가 직교에 가까울수록 커짐). 원래 모델엔 둘을 조절하는 매개변수가 없다.
- **θ 도입**: log P(R) ∝ θ·Σ r_i + (1−θ)·log det(S_R). 이는 커널 L′ = Diag(exp(αr))·S·Diag(exp(αr)), α = θ/(2(1−θ))인 DPP와 같다.
- **한계이득(탐욕 선택용)**: θ·r_i + (1−θ)·(log det(S_{R∪{i}}) − log det(S_R)). 탐욕 알고리즘은 이 식만 바꾸면 된다.
- **실험(Netflix Prize)**: θ가 커지면 MRR이 처음엔 좋아지다 θ≈0.7에서 최고, 이후 조금 떨어진다. 목록 내 다양성 지표(ILAD·ILMD)는 θ가 클수록 단조 감소. θ=1이면 관련도 상위 항목만 반환. 적당한 다양성이 오히려 성능을 높였다.
- **주의**: 0.7은 그 데이터셋·점수 스케일의 결과다. 점수 r의 척도가 달라지면 최적 θ도 달라지므로 자신의 데이터에서 [λ 튜닝](#lambda-tuning-mmr)처럼 검증해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
    R["관련도 합 Σr"] --> M["θ 가중"]
    D["다양성 log det S"] --> N["(1−θ) 가중"]
    M --> F["점수 = θΣr + (1−θ)·logdet S"]
    N --> F
```
```mermaid
flowchart TD
    A["θ=0"] --> A2["다양성만"]
    B["θ≈0.7(Netflix에서 MRR 최고)"] --> B2["균형"]
    C["θ=1"] --> C2["관련도 상위만"]
```

## 예시
```python
# 탐욕 선택 한 단계: 후보 i의 한계이득
gain = theta * r[i] + (1 - theta) * (logdet_with_i - logdet_prev)
```
(논문 식 13을 옮긴 개념 코드.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| DPP의 θ | θ=1이 관련도만 (관련도 가중치) |
| [MMR의 λ](#lambda-tuning-mmr) | 논문마다 방향 다름, 식 확인 필요 |
| [품질·다양성 분해](#dpp-kernel-quality-diversity) | θ가 없는 원래 형태 |

## 더 읽을거리
- [Fast Greedy MAP Inference for DPP to Improve Recommendation Diversity (arXiv 1709.05135)](https://arxiv.org/abs/1709.05135) — 5절 식 (12)(13)과 Netflix θ 실험(PDF 본문 확인).
