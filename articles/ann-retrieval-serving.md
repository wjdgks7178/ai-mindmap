# 근사 최근접 이웃 서빙 (ANN)

> 수백만 개 아이템 중 사용자 벡터와 가장 점수(내적)가 높은 **상위 수백 개 후보를 수십 ms 안에** 뽑기 위해, 모든 아이템을 다 비교하지 않고 **구조(군집·그래프)로 일부만 보는 근사 검색**을 쓴다. 정확도를 조금 내주고 속도를 크게 얻는 거래다.

## 쉽게 말하면
도서관에서 책 한 권을 찾을 때 모든 서가를 돌아보지 않고, 분야 표지판을 보고 가까운 서가 몇 개만 훑는 것이다. 표지판이 잘 만들어졌다면 거의 항상 맞고 훨씬 빠르다.

## 자세히
(YouTube 추천 논문, Covington et al. 2016 + Faiss 위키 본문 확인, 실행은 직접)
- **왜 필요한가(YouTube 논문)**: 서빙은 "수십 ms의 엄격한 지연" 안에 수백만 아이템을 점수화해야 한다. 소프트맥스 확률이 보정될 필요가 없으므로 **사용자 벡터와 비디오 벡터 간 내적 공간의 최근접 이웃 탐색**으로 줄일 수 있고, 범용 라이브러리를 쓴다. 논문은 "A/B 결과가 최근접 탐색 알고리즘 선택에 별로 민감하지 않았다"고 한다. 결과로 "수백 개의 후보 비디오"를 만든다.
- **IVF(역색인) 방식(Faiss)**: 벡터 공간을 k-means로 `nlist`개 셀로 나누고, 질의 때 가장 가까운 `nprobe`개 셀의 목록만 비교한다. 스캔 비율은 대략 nprobe/nlist. nprobe는 질의 때 바꿀 수 있어 **재색인 없이 속도-정확도 균형**을 조절한다. 경험칙 nlist ≈ C·√n. 다른 방식은 그래프 기반 HNSW(M, efSearch), 압축 기반 IVFPQ 등.
- **직접 실험(Faiss 1.16, 50만 벡터 64차원, 내적, 질의 200개, top-100, CPU)**: 정확 검색은 질의당 0.74~0.89 ms. IVFFlat(nlist=1024)은:

| nprobe | **군집 구조 데이터** recall@100 | 속도 향상 | **무작위 가우시안 데이터** recall@100 | 속도 향상 |
|---|---|---|---|---|
| 1 | 1.000 | ×41 | 0.025 | ×54 |
| 4 | 1.000 | ×23 | 0.072 | ×21 |
| 16 | 1.000 | ×7 | 0.192 | ×7 |
| 64 | 1.000 | ×2 | 0.434 | ×2 |

  **데이터 구조에 따라 천지차이**다. 임베딩이 군집을 이루면(2천 군집 + 잡음) nprobe=1에서도 모든 정답을 찾고 41배 빨랐다. 구조 없는 무작위 데이터에서는 nprobe=64까지 올려도 recall 0.43이다. 실제 추천 임베딩은 군집성이 있어 전자에 가깝지만, 데이터마다 **실제 recall을 재서 nprobe를 고르는 것**이 필수다. (이 실험은 장난감 데이터이며 절대 수치는 환경에 따라 다르다.)
- **순서**: 후보 생성(ANN, 수백 개) → 랭킹(정교한 모델, 수십 개). ANN의 recall이 낮으면 정답이 후보에 없어 랭킹이 아무리 좋아도 못 살린다.
- **운영 팁(해석)**: ① 오프라인에서 "정확 검색 대비 recall@K"를 지표로 ② 아이템이 자주 추가·삭제되면 색인 갱신 주기 설계 ③ 필터(지역·재고)는 ANN 후 필터링하면 후보가 줄 수 있어 과다 검색 후 필터링한다.

## 그림으로 보기
```mermaid
flowchart LR
    U["사용자 벡터"] --> N["ANN 색인<br/>아이템 수백만"]
    N --> C["후보 수백 개"]
    C --> R["랭킹 모델"]
    R --> O["최종 수십 개"]
```
```mermaid
flowchart TD
    Q["질의 벡터"] --> P["가까운 nprobe개 셀 선택"]
    P --> S["그 셀의 벡터만 정확 비교"]
    S --> T["상위 K"]
```

## 예시
```python
import faiss, numpy as np
d = 64
quant = faiss.IndexFlatIP(d)
index = faiss.IndexIVFFlat(quant, d, 1024, faiss.METRIC_INNER_PRODUCT)
index.train(item_vecs[:100000]); index.add(item_vecs)
index.nprobe = 8                      # 속도-정확도 손잡이
scores, ids = index.search(user_vecs, 100)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정확 검색 | 모든 아이템 비교, 느림, recall 1 |
| IVF | 군집으로 나눠 일부 셀만 |
| HNSW | 그래프 탐색, 메모리 큼 |
| PQ | 벡터 압축, 메모리 절약 |
| [후보 샘플링과 중요도 가중](#candidate-sampling-importance-weight) | 학습 시 소프트맥스 근사(서빙의 ANN과 짝) |

## 더 읽을거리
- [Deep Neural Networks for YouTube Recommendations (RecSys 2016)](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/45530.pdf) — 서빙 때 내적 공간 최근접 탐색(본문 확인).
- [Faiss indexes (GitHub wiki)](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes) — IVFFlat, nlist·nprobe, HNSW, IVFPQ(본문 확인).
