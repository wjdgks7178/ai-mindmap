# 임베딩 양자화

> 임베딩 벡터의 **값 정밀도를 낮춰(float32 → int8 또는 1비트) 저장 공간과 검색 시간을 줄이는** 기법. 이진 양자화는 메모리를 **32배**, int8은 **4배** 줄이며, 상위 후보를 원래 정밀도로 **다시 점수화(rescoring)**하면 성능 손실을 크게 줄일 수 있다.

## 쉽게 말하면
**고해상도 사진을 썸네일로 줄여 검색**하는 것과 같다. 수억 장을 원본으로 비교하면 느리고 저장 공간이 부족하니 먼저 작은 썸네일로 후보를 추린 뒤, 마지막 몇 장만 원본으로 다시 비교한다.

## 자세히
(Sentence Transformers *Embedding Quantization* 문서, 직접 읽음 + NumPy로 크기 직접 확인)
- **이진(binary) 양자화**: float32 값을 **1비트**로 바꿔 메모리·저장을 **32배** 줄인다. 정규화된 임베딩에서 **0보다 크면 1, 아니면 0**. 검색은 **해밍 거리**(두 비트열이 다른 위치의 수, 작을수록 관련성 높음)로 한다. 비트는 `np.packbits`로 **바이트에 묶어** 저장하므로 1024차원(float32 4,096바이트)이 **128바이트**가 된다(직접 확인: 2개 임베딩 8,192바이트 → 256바이트).
- **스칼라(int8) 양자화**: float32의 연속 범위를 **256개 이산 값(−128~127)**으로 매핑해 **4배** 줄인다. 차원별 **최솟값·최댓값**으로 구간을 정하며 이를 위해 **보정(calibration) 데이터셋**이 필요하다. **보정 데이터의 선택이 성능에 크게 영향**을 주며, 충분히 큰 임베딩 묶음·명시적 범위·보정 데이터를 주지 않으면 구간이 불안정하다는 경고가 뜬다.
- **재점수(rescoring)**: `rescore_multiplier × top_k`개를 양자화 검색으로 가져온 뒤 **float32 질의 임베딩으로 다시 점수화**한다. 문서는 이진 양자화에서 이 방법으로 **검색 성능의 최대 약 96%를 유지**하면서 메모리·디스크 **32배 절감**, 검색 **최대 32배 가속**이라 설명한다. (구체 수치는 문서의 일반 서술이며 내 데이터에서 달라진다.)
- **사용법**: `model.encode(..., precision="binary")` 또는 `quantize_embeddings(embeddings, precision="int8", calibration_embeddings=...)`.
- **실무 팁(해석)**: ① 원본 float 임베딩은 **디스크에 보관**하고 양자화본을 메모리 인덱스로 쓴다 ② [마트료시카 임베딩](#matryoshka-embeddings)의 차원 축소와 **결합**하면 더 줄일 수 있다 ③ 도입 전 **recall@k를 측정**해 손실을 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
    F["float32 1024차원 4,096B"] --> B["이진 양자화 128B (32배↓)"]
    F --> I["int8 양자화 1,024B (4배↓)"]
    B --> H["해밍 거리 후보 검색"]
    H --> R["상위 후보를 float32로 재점수"]
```
```mermaid
flowchart TD
    S["양자화"] --> P1["메모리·디스크 절감"]
    S --> P2["검색 속도↑"]
    S --> C["정밀도 손실 → 재점수로 완화"]
```

## 예시
```python
from sentence_transformers.quantization import quantize_embeddings
emb = model.encode(docs, normalize_embeddings=True)              # float32
b = quantize_embeddings(emb, precision="ubinary")                # 1024차원 → 128바이트
# 검색: 질의도 이진화해 해밍 거리로 후보 → float32 질의로 재점수
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [모델 양자화](#quantization) | 모델 가중치의 정밀도를 낮춤. 임베딩 양자화는 저장된 벡터의 정밀도를 낮춤 |
| [임베딩 자르기](#embedding-truncation) | 차원 수를 줄임. 양자화는 값당 비트를 줄임 |
| [이진 양자화](#binary-quantization) | 1비트 방식. 임베딩 양자화의 한 종류 |
| [제품 양자화](#product-quantization) | 벡터를 조각내 코드북으로 압축하는 다른 기법 |

## 더 읽을거리
- [Sentence Transformers: Embedding Quantization](https://sbert.net/examples/sentence_transformer/applications/embedding-quantization/README.html) — 이진·int8·재점수·사용법(앞 100,000자 직접 읽음).
