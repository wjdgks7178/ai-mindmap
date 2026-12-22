# 횟수의 로그 변환

> 재생·클릭 횟수 r에 **로그**를 씌워 신뢰도로 쓰는 변환(예: c = 1 + α·log(1 + r/ε)). 많이 소비한 헤비 유저·인기 항목의 영향이 폭주하지 않게 한다.

## 쉽게 말하면
100번 들은 곡과 10,000번 들은 곡의 차이가 정말 100배일까? 로그를 쓰면 "많이 들었다"는 사실은 반영하되 숫자가 커져도 증가가 완만해진다.

## 자세히
- **Hu 등(2008)**: 기본 신뢰도는 c = 1 + α·r이지만, 변환 방식은 여러 가지이며 **c = 1 + α·log(1 + r/ε)** 도 제안한다([신뢰도 가중 ALS](#confidence-weighted-als)).
- **Johnson(2014, Logistic MF)**: 같은 로그 변환 형태를 소개([로지스틱 행렬 분해](#logistic-matrix-factorization)).
- **효과**: 큰 횟수의 선형 증가를 완화해 소수 헤비 유저·인기 곡이 학습을 지배하는 것을 막는다(해석).
- **조정**: ε는 로그 안의 스케일, α는 전체 신뢰도 크기. 검증 데이터로 정한다.
- 비슷한 포화 효과를 [BM25 가중](#bm25-weighting-implicit)이 길이 정규화·희귀도와 함께 제공.

## 그림으로 보기
```mermaid
flowchart LR
    R["횟수 r"] --> L["log(1 + r/ε)"] --> C["c = 1 + α·log(...)"] --> W["가중 손실"]
```
```mermaid
flowchart TD
    A["선형: 1→1000 배 증가"] --- B["로그: 증가 완만"]
```

## 예시
```python
import numpy as np
conf = 1.0 + alpha * np.log1p(counts / eps)
```

## 헷갈리는 것과 비교
| 변환 | 특징 |
|---|---|
| 선형 c=1+αr | 단순, 헤비 유저 영향 큼 |
| 로그 | 포화 완만 |
| [BM25](#bm25-weighting-implicit) | 포화 + 길이·희귀도 |

## 더 읽을거리
- [Collaborative Filtering for Implicit Feedback Datasets (Hu 등, 2008)](http://yifanhu.net/PUB/cf.pdf) — 로그 신뢰도 제안.
- [Logistic Matrix Factorization (Johnson, 2014)](https://web.stanford.edu/~rezab/nips2014workshop/submits/logmat.pdf) — 같은 변환.
