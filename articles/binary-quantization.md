# 이진 양자화

> 벡터를 **각 차원의 부호(0/1)로 줄인 비트 벡터**로 바꿔 인덱스를 작고 빠르게 만들고, 상위 후보를 원본 벡터로 **재정렬**해 정확도를 보완하는 방법.

## 쉽게 말하면
사진을 흑백 윤곽(비트)으로 빠르게 대충 비교해 후보를 고르고, 마지막에 원본 사진으로 정밀 비교하는 것이다.

## 자세히
(pgvector README 직접 확인.)
```sql
CREATE INDEX ON items USING hnsw ((binary_quantize(embedding)::bit(3)) bit_hamming_ops);
SELECT * FROM (
  SELECT * FROM items ORDER BY binary_quantize(embedding)::bit(3) <~> binary_quantize('[1,-2,3]') LIMIT 20
) ORDER BY embedding <=> '[1,-2,3]' LIMIT 5;
```
- 안쪽 질의가 **압축 인덱스로 후보 20개**를 가져오고 바깥 질의가 **원본 벡터로 재정렬**해 5개를 돌려준다.
- 해밍 거리 연산자 `<~>`, 연산자 클래스 `bit_hamming_ops`. `bit`은 64,000차원까지 인덱싱.
- 일반 성질: 저장·속도는 이득이나 정확도 손실을 재정렬로 줄여야 한다.

## 그림으로 보기
```mermaid
flowchart TD
  Q["질의"] --> B["이진 인덱스로 후보 N개"]
  B --> R["원본 벡터로 재정렬"]
  R --> T["상위 k"]
```

## 예시
후보 20개를 5개로 줄이는 2단계 질의(위 SQL).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 이진 양자화 | 작고 빠름, 손실 |
| halfvec | 정밀도 절반 |

## 더 읽을거리
- [GitHub: pgvector/pgvector](https://github.com/pgvector/pgvector) — README 직접 읽음.
