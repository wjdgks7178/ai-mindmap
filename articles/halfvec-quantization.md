# halfvec와 이진 양자화

> 벡터를 **16비트(halfvec) 또는 1비트(bit)로 줄여 저장·인덱싱**해 용량을 아끼고, 인덱스가 다룰 수 있는 차원 한도를 늘리는 pgvector의 압축 방법이다. 정밀도가 떨어지는 만큼 필요하면 원본으로 **재정렬(re-ranking)**한다.

## 쉽게 말하면
사진 원본(32비트 실수)을 그대로 쌓아 두면 창고가 금방 찬다. 반 크기로 줄인 사본(halfvec)이나, 밝으면 1·어두우면 0으로만 적은 초압축 썸네일(bit)로 1차 후보를 빨리 고른 뒤, 후보 몇 장만 원본으로 꼼꼼히 다시 비교하는 방식이다.

## 자세히
(출처: pgvector README를 열어 확인, 2026-12-05.)
- **halfvec**: 값당 2바이트. 저장 크기 `2 × 차원 + 8` 바이트(vector는 `4 × 차원 + 8`). 저장 한도 16,000차원, **인덱스 한도 4,000차원**(vector는 2,000).
- **반정밀도 인덱싱**: 원본은 `vector`로 두고 인덱스 식에서만 캐스팅해 인덱스를 작게 만든다. 질의도 같은 캐스트를 써야 인덱스를 탄다.
  `CREATE INDEX ON items USING hnsw ((embedding::halfvec(3)) halfvec_l2_ops);`
- **bit(이진 벡터)**: 저장 `차원/8 + 8` 바이트, 인덱스 한도 64,000차원. 연산자는 `<~>`(해밍), `<%>`(자카드).
- **이진 양자화**: `binary_quantize()`가 vector/halfvec를 bit로 바꾼다(부호 기준이라고 이해하면 된다. 정확한 규칙은 문서 확인). 인덱스는 `bit_hamming_ops`로 만든다.
- **재정렬**: 양자화로 정밀도가 떨어지므로 양자화 인덱스로 후보를 넉넉히(예: 20개) 뽑고, 원본 벡터 거리로 다시 정렬해 상위(예: 5개)를 낸다.
- **sparsevec(희소 벡터)**: `{인덱스:값,...}/차원` 형식, 저장 `8 × 0이 아닌 원소 + 16` 바이트. HNSW 인덱스는 0이 아닌 원소 1,000개까지.
- **트레이드오프(일반 지식)**: 압축할수록 용량·속도는 좋아지고 재현율은 떨어진다. 자기 데이터로 [재현율](#ann-recall-tradeoff)을 측정해 정한다.

## 그림으로 보기
```mermaid
flowchart LR
  V["vector: 4바이트/차원"] --> H["halfvec: 2바이트/차원"]
  V --> B["bit: 1비트/차원"]
```
```mermaid
flowchart TD
  Q["질의"] --> I["bit 인덱스로 후보 20개<br/>해밍 거리"]
  I --> R["원본 벡터로 거리 재계산"]
  R --> T["상위 5개 반환"]
```

## 예시
```sql
-- 이진 양자화 + 재정렬
SELECT * FROM (
  SELECT * FROM items
  ORDER BY binary_quantize(embedding)::bit(3) <~> binary_quantize('[1,-2,3]')
  LIMIT 20
) ORDER BY embedding <=> '[1,-2,3]' LIMIT 5;
```
용량 계산: 1,536차원이면 vector ≈ 6,152바이트, halfvec ≈ 3,080바이트, bit ≈ 200바이트(문서 공식으로 계산).

## 헷갈리는 것과 비교
| 타입 | 값당 크기 | 인덱스 차원 한도 | 특징 |
|---|---|---|---|
| vector | 4B | 2,000 | 기본, 정밀 |
| halfvec | 2B | 4,000 | 절반 용량 |
| bit | 1bit | 64,000 | 최소 용량, 재정렬 권장 |
| sparsevec | 0이 아닌 값만 | 비영 1,000(HNSW) | 희소 표현 |
| [IVFFlat](#ivfflat-index) / [HNSW](#hnsw-index) | 인덱스 종류(위 타입 모두 지원) | | |

## 더 읽을거리
- [pgvector README](https://github.com/pgvector/pgvector) — halfvec, bit, binary_quantize, 재정렬, sparsevec(열어 확인).
