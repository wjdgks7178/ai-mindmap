# FPMC

> **FPMC(Factorized Personalized Markov Chains, Rendle 2010)**는 "직전에 산 것 다음에 뭘 살까"(마르코프 연쇄)와 "이 사람의 일반 취향"(행렬 분해)을 **하나의 점수 식**으로 합친 순차 추천 모델이다. 희소해서 비어 있는 전이 표를 분해로 채운다.

## 쉽게 말하면
편의점 점원이 두 가지를 같이 본다. ① 이 손님이 방금 컵라면을 샀으니 다음엔 음료수를 살 확률이 높다(직전 행동), ② 이 손님은 원래 건강식을 좋아한다(개인 취향). 둘을 더해 추천한다.

## 자세히
(Rendle, Freudenthaler, Schmidt-Thieme, WWW 2010 논문 본문 확인)
- **두 모델의 한계**: 행렬 분해(MF)는 사용자의 일반 취향만 알고 순서를 모른다. 마르코프 연쇄(MC)는 직전 행동만 보고 사용자 개인차를 모른다. 또 MC의 전이 표는 너무 희소하다.
- **전이 큐브 분해**: 사용자 u, 직전 아이템 l, 다음 아이템 i의 3차원 전이 "큐브"를 **쌍별 상호작용 모델**로 분해한다(논문 식 16):
  â(u,l,i) = ⟨V_UI[u], V_IU[i]⟩ + ⟨V_IL[i], V_LI[l]⟩ + ⟨V_UL[u], V_LU[l]⟩
  즉 ① 사용자↔다음 아이템(개인 취향), ② 직전↔다음 아이템(전이), ③ 사용자↔직전 아이템 세 쌍의 내적 합이다. 논문은 Tucker·PARAFAC보다 복잡도가 낮다고 설명한다.
- **MC와 MF를 포함**: 사용자 항을 빼면 개인화 없는 분해 마르코프 연쇄(FMC, 식 17), 전이 항을 빼면 보통의 행렬 분해가 된다. FPMC는 둘을 모두 포함하는 모델이다.
- **장바구니 확장(식 18)**: 직전 장바구니의 각 아이템 l에 대한 확률을 평균 내서 다음 장바구니 안 아이템 확률을 구한다.
- **학습**: 사용자·시점별로 산 아이템이 안 산 아이템보다 높게 순위 매겨지도록 BPR(쌍별 랭킹) 방식을 확장해 최적화한다.
- **희소 전이 표**(논문 Table 2): 약국 데이터 희소 버전은 전이 표 5,155만 칸 중 **0이 아닌 칸이 12.1%**, 조밀 버전은 88.6%.
- **논문 결과**: 온라인 쇼핑(Rossmann) 두 데이터셋에서 "FMC가 단순 횟수 센 MC보다 좋고, FPMC가 MF·MC·FMC를 모두 앞선다". 희소 데이터에서 FMC의 이득이 더 크고(빈칸 채우기+과적합 방지), 조밀 데이터에서는 MF가 MC를 앞서지만 FPMC는 둘 다 이긴다. 가장 큰 모델(k=128) 학습은 희소 데이터에서 MF 약 4시간, FMC 31시간, FPMC 34시간.
- **해석**: 이후 GRU4Rec·SASRec 같은 신경망 모델이 나오기 전의 고전 기준선이라 지금도 논문 비교표에 자주 등장한다.

## 그림으로 보기
```mermaid
flowchart LR
    U["사용자 u"] --> A["취향 항<br/>⟨u, 다음 i⟩"]
    L["직전 아이템 l"] --> B["전이 항<br/>⟨l, 다음 i⟩"]
    U --> C["사용자-직전 항<br/>⟨u, l⟩"]
    L --> C
    A --> S["합 = 점수 â(u,l,i)"]
    B --> S
    C --> S
```
```mermaid
flowchart TD
    MF["행렬 분해<br/>취향만, 순서 모름"] --> F["FPMC"]
    MC["마르코프<br/>순서만, 개인차 모름"] --> F
```

## 예시
```python
import numpy as np
k = 8
VUI, VIU = np.random.randn(100,k), np.random.randn(500,k)   # 사용자↔다음 아이템
VIL, VLI = np.random.randn(500,k), np.random.randn(500,k)   # 다음 아이템↔직전 아이템
def score(u, l, i):
    return VUI[u] @ VIU[i] + VIL[i] @ VLI[l]                # (사용자-직전 항 생략한 단순형)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FPMC | 마르코프 + 행렬 분해, 사용자 개인화 |
| FMC | 개인화 없는 분해 마르코프 연쇄 |
| MC(횟수 기반) | [전이 행렬](#transition-matrix-sparse)을 그대로 셈 |
| [GRU4Rec](#gru4rec) | 신경망으로 전체 세션을 읽음 |

## 더 읽을거리
- [Factorizing Personalized Markov Chains for Next-Basket Recommendation (Rendle et al., WWW 2010)](https://www.ismll.uni-hildesheim.de/pub/pdfs/RendleFreudenthaler2010-FPMC.pdf) — 모델 식 15~18, 표 2, 결과(본문 확인).
