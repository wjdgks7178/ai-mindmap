# 최대 내적 검색(MIPS)

> MIPS(Maximum Inner Product Search)는 쿼리 벡터 q와 **내적 q·x가 가장 큰** 아이템 x를 데이터베이스에서 찾는 문제다. 행렬분해·투타워 추천의 "후보 생성"이 정확히 이 문제다.

## 쉽게 말하면
사용자 취향 벡터와 영화 벡터를 곱해 점수가 높은 영화를 고르는 일이다. 영화가 수백만 개면 하나하나 곱할 수 없어서, 빠르게 "대충 맞는" 상위 몇 개를 찾아내는 기술이 필요하다.

## 자세히
- **왜 어려운가**: 내적은 거리 척도가 아니다. 노름이 큰 벡터가 이긴다(q·x = ‖q‖‖x‖cos). 그래서 가까운 이웃 찾기(NNS)용 LSH·트리를 그대로 쓸 수 없다. Shrivastava & Li(NeurIPS 2014, arXiv 1405.5869)는 표준 LSH 틀이 MIPS에 부족하다고 지적하고, 쿼리와 데이터를 *다르게* 변환하는 **비대칭 LSH**로 처음으로 증명 가능한 서브리니어 시간 MIPS 알고리즘을 제시했다고 주장한다(초록 확인; Netflix·MovieLens에서 평가).
- **쿼리 노름은 순위와 무관**: 한 쿼리에 대해 모든 후보에 공통이므로 순위를 바꾸는 건 아이템 노름뿐이다(Faiss 문서 확인).
- **MIPS를 NNS로 바꾸기**: 벡터에 차원 하나를 추가하면 MIPS가 L2 최근접 탐색과 수학적으로 같아진다(Bachrach 외 2014; Faiss 위키 인용). 단 양자화·다른 색인 구조에서는 잘 안 맞을 수 있다고 Faiss 문서가 주의한다 → [Xbox 변환](#xbox-transformation).
- **코사인이 필요하면**: 쿼리와 DB 벡터를 모두 L2 정규화하고 내적 색인(`METRIC_INNER_PRODUCT`)으로 검색한다. 정규화된 벡터에서는 L2²=2−2·내적이라 L2와도 같은 순위다.
- **실무 도구**: Faiss, ScaNN, HNSW 기반 라이브러리 등이 내적 검색을 지원한다(지원 범위는 버전별 확인).

## 그림으로 보기
```mermaid
flowchart LR
  Q["쿼리 벡터 q"] --> M["MIPS 색인"]
  X["아이템 벡터 수백만"] --> M
  M --> T["내적 상위 K개<br/>(근사)"]
```
```mermaid
flowchart TD
  A["MIPS 문제"] --> B["차원 +1 변환"]
  B --> C["L2 최근접 탐색 문제"]
  C --> D["기존 NNS 색인 사용"]
  A --> E["비대칭 LSH"]
```

## 예시
```python
import faiss, numpy as np
index = faiss.IndexFlatIP(d)       # 내적 색인
index.add(item_vecs.astype('float32'))
D, I = index.search(user_vec[None].astype('float32'), 10)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MIPS | 내적이 최대인 벡터 |
| NNS(최근접 이웃) | 거리가 최소인 벡터 |
| 코사인 검색 | 정규화한 MIPS |
| [각도 유사도 랭킹](#angular-similarity-ranking) | 노름을 지우고 방향만 |

## 더 읽을거리
- [Asymmetric LSH for sublinear time MIPS (arXiv 1405.5869)](https://arxiv.org/abs/1405.5869) — 초록 직접 읽음.
- [Faiss Wiki: MetricType and distances](https://github.com/facebookresearch/faiss/wiki/MetricType-and-distances) — 내적·코사인·L2 관계(직접 읽음).
