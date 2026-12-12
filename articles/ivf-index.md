# IVF 군집 색인

> IVF(Inverted File Index)는 **벡터를 군집(셀)으로 나눠 두고, 질의와 가까운 몇 개 셀만 뒤지는 방식**으로 전수 비교를 피하는 근사 검색 색인이다.

## 쉽게 말하면
도서관을 "과학·역사·소설 구역"으로 나눠 두면, 과학 책을 찾을 때 과학 구역만 훑으면 된다. 가끔 경계에 걸친 책을 놓치지만 훨씬 빠르다. 얼마나 많은 구역을 볼지(`nprobe`)로 속도와 정확도를 맞춘다.

## 자세히
(Pinecone Faiss 시리즈 "Composite indexes" 직접 읽음, 2026-12-12. 수치는 해당 글의 Sift1M 실험.)
- **구조**: 벡터를 Voronoi 셀로 나눈다. 셀마다 중심(centroid)이 있고 각 벡터는 한 셀에 속한다. 질의는 모든 중심과 비교해 가까운 셀만 탐색하므로 **비전수(non-exhaustive)** 검색이다.
- **nlist**: 셀 개수. `IVF256`이면 nlist=256. 학습 데이터가 충분해야 하며 글은 **nlist의 30배 이상** 학습 벡터를 권한다. 100만 벡터에 이론상 65536을 말하지만 실제로는 16384 이하가 현실적이라 하고, 글의 최고 IVF+HNSW 결과는 nlist=4096.
- **nprobe**: 질의마다 탐색할 셀 수. 기본 1. 올리면 재현율↑ 시간↑.
- **속도-재현율(글의 표)**: `IVF256,PQ32x8`에서 nprobe 1 → 재현율 30%, 136µs / nprobe 8 → 74%, 729µs(약 5배 느려짐), 메모리 40MB. `IVF4096_HNSW32,Flat`은 기본 1에서 25%·58.9µs, nprobe 146에서 100%·916µs, 메모리 523MB. 메모리는 nprobe가 아니라 벡터 저장 방식(Flat 약 520MB, [PQ](#product-quantization) 압축 약 40MB)이 좌우.
- pgvector의 IVFFlat([pgvector](#pgvector))이 이 구조다. [HNSW](#hnsw-index)와 조합하기도 한다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["질의 벡터"] --> C["셀 중심들과 비교"]
  C --> N["가까운 nprobe개 셀 선택"]
  N --> S["그 셀 안에서만 정밀 비교"]
  S --> R["상위 k"]
```
```mermaid
flowchart TD
  A["nprobe 작음"] --> B["빠름, 재현율 낮음"]
  C["nprobe 큼"] --> D["느림, 재현율 높음"]
```

## 예시
- 100만 벡터를 `IVF4096`으로 나눠 놓고 nprobe를 8→32로 올리며 [recall@k](#ndcg-recall-eval)가 목표(예: 95%)에 닿는 최소 값을 찾는다.
- 학습 데이터가 적으면 nlist를 줄인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| IVF | 군집으로 탐색 범위 축소 |
| [HNSW](#hnsw-index) | 그래프 탐색 |
| [PQ](#product-quantization) | 벡터 압축(IVF와 흔히 결합: IVFPQ) |
| [역색인](#inverted-index) | 단어→문서(이름이 비슷하지만 다름) |

## 더 읽을거리
- [Composite indexes — Pinecone](https://www.pinecone.io/learn/series/faiss/composite-indexes/) — nlist·nprobe와 Sift1M 수치, 직접 읽음.
