# 자카드 거리

> 두 집합이 얼마나 다른지를 1 − (교집합 ÷ 합집합)으로 재는 거리. 자카드 지수(= IoU)의 짝이다.

## 쉽게 말하면
두 사람이 산 물건 목록을 비교한다고 하자. 둘 다 산 물건이 얼마나 되는지를 "둘 중 누구라도 산 물건 전체"로 나눈 것이 자카드 지수(비슷함)이고, 1에서 뺀 것이 자카드 거리(다름)다. 아무도 안 산 물건 수천 개는 세지 않는다.

## 자세히
(위키피디아 Jaccard index 기준)
- **자카드 지수**: J(A,B) = |A∩B| / |A∪B|, 범위 0~1. 위키는 이를 "intersection over union(IoU)"이라 부른다.
- **자카드 거리**: d_J = 1 − J = (|A∪B| − |A∩B|) / |A∪B|. 유한 집합들 위에서 삼각부등식을 만족하는 **거리 함수(metric)**다. Tanimoto 거리는 정의에 따라 metric이 아닐 수 있다.
- **Dice와의 관계**: Dice 계수 S에 대해 J = S/(2−S), S = 2J/(1+J). 둘은 단조 관계라 순위는 같다.
- **예시**(위키): 상품 1,000개인 가게에서 A는 소금·후추, B는 소금·설탕을 샀다. 교집합 {소금}=1, 합집합=3 → J=1/3, d_J=2/3. 단순 일치 계수는 997개의 "둘 다 안 산 것"을 일치로 세어 약 0.998이 나오지만 자카드는 공동 부재를 무시해 희소 데이터에 적합하다.
- **MinHash**: 정확한 자카드 계산이 큰 데이터에서 비싸므로 위치 민감 해싱인 MinHash로 작은 고정 크기 서명으로 근사한다.
- **scikit-learn**: `jaccard_score(y_true, y_pred, average=...)`. 다중 레이블은 레이블별 이진 문제로 보고 `micro`/`macro`/`weighted`/`samples` 평균 선택. 문서 예에서 행 하나는 교집합 {1,2}, 합집합 {0,1,2}라 2/3.
- 컴퓨터 비전에서는 박스·마스크의 집합 겹침이므로 같은 식이 [IoU](#iou-intersection-over-union)다.

## 그림으로 보기
```mermaid
flowchart LR
    A["집합 A"] --> I["교집합 크기"]
    B["집합 B"] --> I
    A --> U["합집합 크기"]
    B --> U
    I --> J["J = 교집합 / 합집합"]
    U --> J
    J --> D["거리 = 1 − J"]
```
```mermaid
flowchart TD
    J1["Jaccard J"] <-->|"J = S/(2−S)"| S1["Dice S"]
    J1 --> IoU["IoU (박스·마스크)"]
    J1 --> MH["MinHash로 근사"]
```

## 예시
```python
from sklearn.metrics import jaccard_score
import numpy as np
jaccard_score(np.array([0,1,1]), np.array([1,1,1]))  # 0.666...
```
문서 중복 탐지에서 두 문서의 단어 집합 자카드 유사도가 0.8 이상이면 중복 후보로 보고, 대규모에서는 MinHash로 후보를 먼저 거른다(일반적 방법).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 자카드 지수 | 비슷함(1이면 동일) |
| 자카드 거리 | 다름(0이면 동일), 1 − J |
| Dice | 교집합을 2배로 세어 더 관대, 단조 관계 |
| 코사인 유사도 | 벡터 방향 비교, 집합의 크기 비율이 아님 |

## 더 읽을거리
- [Jaccard index (Wikipedia)](https://en.wikipedia.org/wiki/Jaccard_index) — 정의·거리 성질·Dice 관계.
- [sklearn jaccard_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.jaccard_score.html) — 평균 옵션과 예제.
