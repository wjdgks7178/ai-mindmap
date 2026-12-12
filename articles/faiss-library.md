# Faiss 라이브러리

> Faiss는 **Meta가 개발한, 밀집 벡터의 유사도 검색과 군집화를 효율적으로 해 주는 오픈소스 라이브러리**다. 압축·그래프·GPU 색인을 한 도구에 모았다.

## 쉽게 말하면
수백만 장의 사진 "특징 좌표" 중 질문과 가장 가까운 것을 순식간에 꺼내 주는 **벡터 전용 검색 엔진 부품**이다. 벡터 DB 제품 안에서도 부품으로 쓰이는 경우가 많다.

## 자세히
(GitHub facebookresearch/faiss README 직접 읽음, 2026-12-12.)
- **개발**: Meta의 DI4AI와 FAIR 그룹이 주로 개발. 라이선스 **MIT**.
- **기능**: 어떤 크기의 벡터 집합도 검색(RAM에 안 들어가는 크기 포함), k-means 대체 군집화, 평가·파라미터 튜닝 지원 코드.
- **거리**: L2와 내적. 코사인 유사도는 **정규화한 벡터의 내적**으로 구현한다.
- **색인 종류**: 정확 검색 기준선(Flat), 이진·압축 양자화 코드([곱 양자화](#product-quantization) 등)로 수십억 규모를 메모리에 올리는 색인, [HNSW](#hnsw-index)·NSG 같은 그래프 색인. 각각 검색 시간·품질·메모리·학습/추가 시간의 균형이 다르다.
- **CPU·GPU**: CPU 기본, 일부 알고리즘은 CUDA/ROCm GPU 구현(`GpuIndexFlatL2`가 `IndexFlatL2` 자리를 대체), 단일·다중 GPU 지원.
- **언어·설치**: 대부분 C++, Python/numpy 래퍼 완비. PyPI에 `faiss-cpu`, `faiss-gpu`, `faiss-gpu-cuvs`. 핵심 의존성은 BLAS.
- **논문**: "The Faiss library"(Douze 외, 2024, arXiv:2401.08281).

## 그림으로 보기
```mermaid
flowchart LR
  E["임베딩 벡터들"] --> I["Faiss 색인 생성"]
  I --> S["질의 벡터로 검색"]
  S --> K["상위 k 이웃 ID와 거리"]
```
```mermaid
flowchart TD
  F["Faiss 색인 선택"] --> A["Flat: 정확·느림"]
  F --> B["HNSW: 빠름·메모리 큼"]
  F --> C["IVF+PQ: 압축·대규모"]
```

## 예시
```python
import faiss, numpy as np
d = 128
xb = np.random.rand(10000, d).astype('float32')
index = faiss.IndexFlatL2(d)   # 정확 검색
index.add(xb)
D, I = index.search(xb[:3], 5) # 상위 5개
```
규모가 커지면 `IndexHNSWFlat` 또는 `IndexIVFPQ`로 바꾼다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Faiss | 검색 라이브러리(저장·메타데이터 관리는 직접) |
| 벡터 DB | 저장·필터·API까지 갖춘 제품(내부에 Faiss류 사용) |
| [역색인](#inverted-index) | 단어 기반 텍스트 색인 |

## 더 읽을거리
- [facebookresearch/faiss](https://github.com/facebookresearch/faiss) — 기능·설치·논문 목록, 직접 읽음.
