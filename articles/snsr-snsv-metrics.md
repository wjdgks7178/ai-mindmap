# SNSR·SNSV 지표

> 민감 속성별 추천 목록의 **중립 목록과의 유사도**를 구한 뒤, 그 범위(최대−최소 = SNSR)와 분산(표준편차 = SNSV)으로 불공정을 요약하는 두 지표. 값이 클수록 불공정하다.

## 쉽게 말하면
학생 반별 평균 점수가 있을 때, 최고 반과 최저 반의 차이(범위)와 반 점수들이 흩어진 정도(표준편차)로 학교 내 격차를 재는 것과 같다.

## 자세히
FaiRLLM(arXiv 2305.07609, HTML 본문 확인).
- **SNSR(Sensitive-to-Neutral Similarity Range)**: 가장 유리한 집단과 가장 불리한 집단 사이의 유사도 **격차(범위)**.
- **SNSV(Sensitive-to-Neutral Similarity Variance)**: 속성 값들에 걸친 유사도의 **표준편차**(이름은 분산이지만 논문 설명은 표준편차).
- **둘 다 값이 클수록 불공정.** 입력 유사도 측정은 Jaccard@K, SERP*@K, PRAG*@K 등([목록 자카드 유사도](#jaccard-list-similarity)).
- **쓰임**: 속성(나이·국가·성별 등)마다 계산해 어떤 속성에서 격차가 큰지 비교. ChatGPT 결과에서 PRAG* 기준 음악은 종교·대륙·직업·국가, 영화는 인종·국가·대륙·종교의 SNSV가 높았다.
- **한계(추론)**: 중립 목록을 기준으로 삼아 "중립 = 공정"이라고 가정한다. 중립 목록 자체가 편향되어 있으면 이 지표는 잡지 못한다. 또 유사도가 낮은 것이 반드시 해롭다는 뜻은 아니다.

## 그림으로 보기
```mermaid
flowchart LR
    S1["속성값별 유사도 s1..sn"] --> R["SNSR = max − min"]
    S1 --> V["SNSV = std(s)"]
    R --> U["불공정 크기"]
    V --> U
```
```mermaid
flowchart TD
    A["유리한 집단 유사도 높음"] --- B["불리한 집단 유사도 낮음"]
    A --> G["격차 = SNSR"]
    B --> G
```

## 예시
```python
import numpy as np
sims = np.array([0.62, 0.55, 0.40, 0.58])   # 속성값별 중립과의 유사도(가상)
snsr = sims.max() - sims.min()               # 0.22
snsv = sims.std()                            # 표준편차
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SNSR | 최대-최소 격차 |
| SNSV | 흩어진 정도(표준편차) |
| [중립 vs 민감 지시](#neutral-vs-sensitive-instruction) | 입력 설계 |

## 더 읽을거리
- [Is ChatGPT Fair for Recommendation? (arXiv 2305.07609)](https://arxiv.org/abs/2305.07609) — 지표 정의(HTML 확인).
