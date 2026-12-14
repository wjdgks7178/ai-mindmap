# ANN-Benchmarks

> ANN-Benchmarks는 근사 최근접 이웃(ANN) 검색 라이브러리와 벡터 DB를 **같은 데이터셋·같은 방식으로 비교**하는 벤치마크 도구다. 핵심 결과는 **재현율(정확도)과 초당 질의 수(QPS)의 곡선**이다.

## 쉽게 말하면
자동차를 비교할 때 "최고 속도만" 보지 않고 "연비와 속도를 함께 그린 그래프"로 보는 것과 같다. 벡터 검색도 "빠르지만 부정확"과 "정확하지만 느림" 사이의 곡선을 보고, 같은 정확도에서 누가 더 빠른지 비교한다.

## 자세히
(ANN-Benchmarks GitHub 저장소의 README를 2026-12-14에 읽었다. 저장소는 더 이상 활발히 유지보수되지 않으며 대안으로 VIBE를 안내한다고 README가 밝힌다.)
- **무엇을 재나(README)**: 정밀도(재현율)와 속도의 균형, 즉 "정밀도-성능 프런티어"다. 기여자는 여러 파라미터 설정을 시도해 **프런티어 위의 점만** 남기라고 안내한다.
- **데이터셋(README)**: 학습/테스트로 나뉜 HDF5 파일과 정답 상위 100개 이웃. 예: SIFT(128차원, 유클리드), GloVe(25~200차원, 각도), GIST(960차원), Fashion-MNIST·MNIST(784차원), NYTimes(256차원), DEEP1B(96차원). 집합 유사도용 Jaccard 데이터셋(Kosarak, MovieLens-10M)과 Last.fm, COCO 이미지·텍스트 임베딩(512차원)도 있다.
- **포함된 알고리즘(README)**: Annoy, FAISS, hnswlib, NMSLIB, PyNNDescent, DiskANN, ScaNN, SPTAG 등 라이브러리와 Weaviate, Qdrant, Milvus, Elasticsearch, OpenSearch KNN, Vespa, pgvector, RediSearch 같은 시스템. 약 40개 구현.
- **실행 방법(README)**: `pip install -r requirements.txt` → `python install.py`(알고리즘별 Docker 컨테이너 빌드, 약 10~30분) → `python run.py`(**며칠 걸릴 수 있다**고 경고) → `python plot.py`로 그래프, `python create_website.py`로 사이트. `--dataset`으로 데이터셋을 고르고 각 알고리즘의 `config.yml`에서 파라미터를 바꾼다.
- **방법론 주의(README)**: 벤치마크는 단일 CPU(멀티스레드 없음)이고 `--batch`는 모든 질의를 한 번에 준다. 2025년 4월 결과는 AWS r6i.16xlarge에서 `--parallelism 31`로 측정되었다. 인덱스 **구축 시간**도 중요해 수 시간 넘게 걸리는 구축은 피하라는 원칙이 있다. 대상은 **RAM에 들어가는 데이터셋(차원 약 100~1000)**이며 10억 규모는 별도 big-ann-benchmarks가 다룬다.
- **읽는 법(해석)**: 내 서비스와 데이터 분포·차원·필터 조건이 다르면 순위가 바뀔 수 있으니 **자체 데이터로 재측정**한다. 재현율이 목표(예: 0.95)에 도달한 점들만 비교한다.
- **인용(README)**: Aumüller, Bernhardsson, Faithfull, *Information Systems*, 2019.

## 그림으로 보기
```mermaid
flowchart LR
  P["알고리즘 + 파라미터 여러 설정"] --> M["재현율·QPS 측정"]
  M --> F["프런티어(최고 점들)만 남김"]
  F --> G["재현율-QPS 곡선"]
```
```mermaid
flowchart TD
  A["같은 재현율 0.95에서"] --> B["QPS 높은 쪽이 유리"]
  A --> C["구축 시간·메모리도 함께 확인"]
```

## 예시
- 사내 문서 임베딩 100만 개에 HNSW와 IVF 중 무엇을 쓸지 정할 때, 이 도구를 참고해 후보를 좁히고 자체 데이터로 확인한다.
- 교육 소재: "정확도와 속도는 거래 관계이고 그 거래를 곡선으로 비교한다"는 성능 평가 원리.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 재현율 | 정답 이웃 중 찾아낸 비율 |
| QPS | 초당 처리 질의 수 |
| ANN-Benchmarks | 라이브러리·DB 비교 도구 |
| [HNSW](#hnsw) | 벤치마크에서 비교되는 대표 인덱스 중 하나 |

## 더 읽을거리
- [ANN-Benchmarks (GitHub)](https://github.com/erikbern/ann-benchmarks) — 데이터셋, 알고리즘, 실행법(직접 읽음).
