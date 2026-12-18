# 임베딩 자르기

> 임베딩 벡터의 **앞쪽 일부 차원만 남기고 나머지를 버려** 더 작은 임베딩으로 쓰는 방법. **마트료시카 방식(MRL)으로 학습된 모델**은 앞쪽 차원만 써도 성능이 크게 유지되어 저장·검색 비용을 줄일 수 있다. 자른 뒤에는 **다시 정규화**하는 것이 안전하다.

## 쉽게 말하면
**책의 목차만 보고 내용을 추리는** 것과 같다. 목차(앞쪽 차원)는 전체를 대표하도록 잘 쓰인 책(MRL 모델)이라면 목차만으로도 대부분을 알 수 있다. 목차가 엉망인 책(일반 모델)은 앞부분만 읽으면 오해한다.

## 자세히
(Sentence Transformers *Matryoshka Embeddings* 문서, 직접 읽음 + MRL 논문 초록)
- **자르는 방법**: 모델을 불러올 때 `truncate_dim`을 주면 `encode`가 그 크기로 임베딩을 돌려준다. 문서 예는 `nomic-ai/nomic-embed-text-v1.5`에 `truncate_dim=64`.
  ```python
  model = SentenceTransformer("nomic-ai/nomic-embed-text-v1.5", trust_remote_code=True, truncate_dim=64)
  ```
  유사도는 `model.similarity(...)`로 계산한다. (이 문서는 자른 뒤 **정규화**를 다루지 않는다 — 코사인 유사도를 쓸 때는 자른 벡터를 다시 정규화하는 것이 안전하다는 것은 일반 관행이다.)
- **학습**: `MatryoshkaLoss`가 전체 크기뿐 아니라 **잘린 부분에도 손실을 적용**하고 차원별 손실을 합산한다(가중치 선택 가능). 예: `matryoshka_dims=[768, 512, 256, 128, 64]`. `Matryoshka2dLoss`는 AdaptiveLayerLoss와 결합해 **출력 차원과 층 수를 함께** 줄인다.
- **성능 유지**: STSBenchmark에서 문서는 "임베딩 크기의 **8.3%만 써도** 마트료시카 모델이 성능의 **98.37%**를 유지하고, 일반 모델은 **96.46%**를 유지한다"고 보고한다(특정 벤치마크·모델 기준 수치).
- **주의**: 마트료시카 모델이 **학습·실행이 더 빠르거나 작은 것은 아니다.** **임베딩의 저장과 처리**만 저렴해진다. 또한 **MRL로 학습되지 않은 모델을 자르면** 품질이 크게 떨어질 수 있으므로 모델 카드에서 지원 여부를 확인한다([2단계 검색](#mrl-two-stage-search)).
- **선택 요령(해석)**: 후보 차원(예: 768/256/64)별 **recall@k·nDCG**를 재서 허용 손실 안에서 가장 작은 차원을 고른다([임베딩 모델 고르기](#embedding-model-selection)).

## 그림으로 보기
```mermaid
flowchart LR
    E["768차원 임베딩"] --> T["앞 256차원 남김"] --> N["정규화"] --> S["저장·검색"]
```
```mermaid
flowchart TD
    M["MRL 모델"] --> M1["앞 64차원도 의미 보존 (98%대 유지 보고)"]
    G["일반 모델"] --> G1["자르면 성능 급락 가능"]
```

## 예시
```python
import numpy as np
emb = model.encode(docs)                  # [N, 768]
cut = emb[:, :256]                        # 앞 256차원
cut = cut / np.linalg.norm(cut, axis=1, keepdims=True)   # 재정규화
```
768→256차원이면 저장 용량이 약 1/3로 줄어든다(float32 기준 3,072B → 1,024B).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [2단계 검색](#mrl-two-stage-search) | 자른 벡터로 거른 뒤 전체로 재점수 |
| [임베딩 양자화](#embedding-quantization) | 차원이 아니라 값당 비트를 줄임 |
| PCA 차원 축소 | 데이터에 맞춰 새 축을 찾음. 자르기는 앞쪽 축을 그대로 사용 |
| [마트료시카 임베딩](#matryoshka-embeddings) | 자르기가 잘 통하도록 학습된 임베딩 |

## 더 읽을거리
- [Sentence Transformers: Matryoshka Embeddings](https://sbert.net/examples/sentence_transformer/training/matryoshka/README.html) — `truncate_dim`·`MatryoshkaLoss`·98.37% 유지(직접 읽음).
- [Matryoshka Representation Learning (arXiv 2205.13147)](https://arxiv.org/abs/2205.13147) — 원 논문 초록(직접 읽음).
