# BM25 가중 변환

> 상호작용 횟수 행렬에 **횟수 포화(K1)·길이 정규화(B)·희귀도(IDF)** 를 적용해 가중치를 바꾸는 변환. 정보 검색의 BM25를 추천용 신뢰도 행렬에 쓴 것이다. `implicit` 라이브러리의 `bm25_weight`가 구현한다.

## 쉽게 말하면
어떤 곡을 1,000번 들었다고 1번 들은 곡보다 1,000배 좋아하는 것은 아니다(포화). 곡을 수만 곡 듣는 헤비 유저의 한 번은 덜 믿고(길이 정규화), 아무도 안 듣는 희귀 곡을 들었다면 더 믿는다(희귀도).

## 자세히
(`implicit` 0.7.3 소스 `nearest_neighbours.py`의 `bm25_weight`를 직접 읽음)
- **식(코드 그대로)**: 각 항목 값 x에 대해 `x·(K1+1) / (K1·length_norm + x) · idf`.
  - `idf = log(N) − log1p(bincount(열))` : 많은 사용자가 소비한 항목일수록 작은 가중(N=행 수).
  - `length_norm = (1−B) + B·(행 합 / 평균 행 합)` : 항목을 소비한 양(길이)이 평균보다 크면 가중을 줄임.
- **파라미터**: `K1`(횟수 포화 정도, 함수 기본값 100, `BM25Recommender` 기본 1.2), `B`(길이 정규화 강도, 함수 기본 0.8, 추천기 기본 0.75).
- **의미**: 선형 횟수 대신 포화 곡선이라 소수 헤비 유저·인기 곡의 영향이 줄고 [로그 변환](#log-count-transform)과 비슷한 효과(해석).
- **용도**: 아이템-아이템 최근접 이웃 모델의 거리 계산(README에서 BM25·TF-IDF는 이웃 모델에 쓰임)과 ALS 입력 전처리(사용자가 직접 적용 가능, 해석).

## 그림으로 보기
```mermaid
flowchart LR
    X["횟수 행렬"] --> T["× (K1+1)/(K1·길이정규화 + x)"] --> I["× idf"] --> W["가중 행렬"]
```
```mermaid
flowchart TD
    A["횟수 1→1000"] --> B["가중은 포화 곡선으로 완만히 증가"]
```

## 예시
```python
from implicit.nearest_neighbours import bm25_weight
weighted = bm25_weight(user_item_counts.T.tocsr(), K1=100, B=0.8).T.tocsr()
model.fit(weighted)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| BM25 가중 | 포화+길이+희귀도 |
| [로그 변환](#log-count-transform) | 포화만 |
| [신뢰도 c=1+αr](#confidence-weighted-als) | 선형 증가 |

## 더 읽을거리
- [benfred/implicit (GitHub)](https://github.com/benfred/implicit) — 라이브러리와 BM25·TF-IDF의 이웃 모델 사용.
