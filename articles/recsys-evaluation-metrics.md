# 추천 평가 지표: Precision@k·MAP·NDCG

> 추천·검색 결과는 "순서가 있는 목록"이라, 맞힌 개수뿐 아니라 맞힌 항목이 목록 앞쪽에 있는지를 함께 보는 지표(Precision@k, MAP, DCG/NDCG)로 평가한다.

## 쉽게 말하면
추천 10개 중 좋은 게 3개 있다고 해도, 1~3위에 몰려 있는 것과 8~10위에 있는 것은 사용자 경험이 전혀 다르다. 순위 지표는 "좋은 것이 위에 있을수록 점수를 더 준다".

## 자세히
(위키피디아 정보 검색 평가 지표 기준)
- **Precision@k (P@k)**: 상위 k개 중 관련 있는 결과의 비율. 웹 규모 검색에서 여전히 유용하다고 소개된다. 한계: 상위 k개 **안에서의 순서를 무시**하고, 관련 결과가 k개보다 적은 질의에서는 완벽한 시스템도 1점을 못 받는다.
- **AP·MAP**: 질의별 평균 정밀도 AveP = (Σ P(k)·rel(k)) / (전체 관련 문서 수). rel(k)는 k번째가 관련이면 1. MAP는 질의 Q개에 대한 AveP의 평균. 검색되지 않은 관련 문서는 정밀도 0으로 기여한다.
- **DCG**: 단계별 관련도(등급)를 쓰며 순위가 낮을수록 로그로 할인한다. DCG_p = Σ rel_i / log₂(i+1).
- **NDCG**: DCG를 이상적 정렬의 DCG(IDCG)로 나눈 값. 완벽한 순위면 1.0이라 질의 간 비교가 가능하다.
- **직접 계산한 예(내 계산)**: 추천 4개의 관련도가 [3, 2, 0, 1]이면 DCG = 3/1 + 2/1.585 + 0/2 + 1/2.322 ≈ 4.693, 이상적 순서 [3,2,1,0]의 IDCG ≈ 4.762, NDCG ≈ 0.985. 반면 [1,0,1,0,0]의 P@5는 2/5=0.4.
- **주의**: 오프라인 지표가 높아도 실제 사용자 만족과 다를 수 있으므로 A/B 테스트로 확인한다는 것은 업계의 일반적 관행이다(이번 출처에서 직접 확인하지는 않음).
- 객체 탐지의 [AP](#average-precision-calculation)와 이름은 같아도 계산 대상이 다르다(탐지는 박스 매칭, 추천은 순위 목록).

## 그림으로 보기
```mermaid
flowchart LR
    R["순위 목록: 관련도 [3,2,0,1]"] --> G["i번째 이득 / log2(i+1)"]
    G --> D["DCG = 합"]
    I["이상적 정렬 [3,2,1,0]"] --> ID["IDCG"]
    D --> N["NDCG = DCG / IDCG"]
    ID --> N
```
```mermaid
flowchart TD
    A["P@k: 앞쪽 k개 비율, 순서 무시"] --> B["MAP: 맞힌 위치별 정밀도 평균"]
    B --> C["NDCG: 등급 + 위치 할인 + 정규화"]
```

## 예시
```python
import numpy as np
rel = np.array([3,2,0,1])
dcg = (rel / np.log2(np.arange(2, rel.size+2))).sum()
idcg = (np.sort(rel)[::-1] / np.log2(np.arange(2, rel.size+2))).sum()
print(dcg/idcg)   # 약 0.985
```
뉴스 추천에서 클릭(1/0)만 있으면 P@k·MAP, 별점이나 체류 시간처럼 등급이 있으면 NDCG를 쓴다.

## 헷갈리는 것과 비교
| 지표 | 순서 고려 | 등급 관련도 |
|---|---|---|
| P@k | 아니오 | 아니오 |
| MAP | 예 | 아니오 |
| NDCG | 예 (로그 할인) | 예 |
| [탐지 AP](#average-precision-calculation) | PR 곡선 기반 | 박스 IoU 판정 |

## 더 읽을거리
- [Evaluation measures (information retrieval)](https://en.wikipedia.org/wiki/Evaluation_measures_(information_retrieval)) — P@k·MAP·DCG·NDCG 정의.
