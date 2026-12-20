# NDCG

> 추천·검색 결과의 품질을 "관련도가 높은 항목이 위쪽에 있는가"로 재는 순위 지표. 순위가 낮을수록 점수를 로그로 깎고(DCG), 이상적인 순서의 점수로 나눠(정규화) 0~1 사이 값으로 만든다.

## 쉽게 말하면
시험 점수가 아니라 "답안 제출 순서"에 점수를 주는 방식이다. 가장 좋은 결과를 1위에 놓으면 만점에 가깝고, 같은 결과를 10위에 놓으면 많이 깎인다. 사용자가 보통 위쪽만 본다는 현실을 반영한다.

## 자세히
(위키피디아 정보 검색 평가 지표 기준)
- **DCG**: 단계별 관련도(등급, 예: 0~3)를 쓰며 순위가 낮을수록 로그로 할인한다. DCG_p = Σ_{i=1..p} rel_i / log₂(i+1).
- **NDCG**: DCG를 같은 결과를 관련도 순으로 이상적으로 정렬했을 때의 DCG(IDCG)로 나눈다. NDCG_p = DCG_p / IDCG_p. 완벽한 순위면 **1.0**이고 질의마다 길이·관련도가 달라도 비교할 수 있다.
- **직접 계산한 예**(내 계산): 관련도 [3, 2, 0, 1]이면 DCG ≈ 3/1 + 2/1.585 + 0/2 + 1/2.322 ≈ 4.693, 이상적인 [3, 2, 1, 0]의 IDCG ≈ 4.762, NDCG ≈ 0.985. 만약 가장 좋은 항목(3)이 맨 뒤로 가서 [0, 1, 2, 3]이면 DCG ≈ 0 + 0.631 + 1.0 + 1.292 = 2.923 → NDCG ≈ 0.614(내 계산).
- **P@k와의 차이**: Precision@k는 상위 k개 안의 순서를 무시하지만 NDCG는 위치를 반영한다([추천 평가 지표](#recsys-evaluation-metrics)).
- **쓰임**: 별점·체류 시간처럼 등급이 있는 피드백이 있는 추천·검색 평가. 사용자가 상위 k개만 보는 서비스라면 NDCG@k처럼 k를 고정해 쓴다.
- **주의**(일반 지식): 관련도 라벨 설계(등급 간격)에 따라 값이 달라지고, 오프라인 NDCG가 높아도 실제 만족과 다를 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
    R["순위별 관련도 rel_i"] --> D["할인: rel_i / log2(i+1)"]
    D --> S["DCG = 합"]
    I["이상적 순서의 DCG = IDCG"] --> N["NDCG = DCG / IDCG"]
    S --> N
```
```mermaid
flowchart TD
    G["[3,2,1,0] 이상적"] --> V1["NDCG 1.0"]
    A["[3,2,0,1]"] --> V2["NDCG ≈ 0.985"]
    B["[0,1,2,3] 역순"] --> V3["NDCG ≈ 0.614"]
```

## 예시
```python
import numpy as np
def ndcg(rels):
    rels = np.asarray(rels, dtype=float)
    disc = 1 / np.log2(np.arange(2, len(rels) + 2))
    dcg = (rels * disc).sum()
    idcg = (np.sort(rels)[::-1] * disc).sum()
    return dcg / idcg
print(ndcg([3, 2, 0, 1]))   # 약 0.985
```
뉴스 추천에서 "읽기 완료 시간"을 등급으로 바꿔 NDCG@10을 계산하고 모델 버전 간 비교에 쓴다.

## 헷갈리는 것과 비교
| 지표 | 순서 반영 | 등급 관련도 |
|---|---|---|
| P@k | 아니오 | 아니오 |
| MAP | 예 | 아니오 |
| NDCG | 예 | 예 |
| [MRR](#mean-reciprocal-rank) | 첫 정답 위치만 | 아니오 |

## 더 읽을거리
- [Evaluation measures (information retrieval)](https://en.wikipedia.org/wiki/Evaluation_measures_(information_retrieval)) — DCG·NDCG 정의.
