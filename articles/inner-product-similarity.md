# 내적 유사도

> pgvector의 **`<#>`는 음의 내적**을 돌려준다. Postgres 인덱스 스캔이 **오름차순만 지원**해서 부호를 뒤집었기 때문이므로, 실제 내적은 −1을 곱해 얻는다.

## 쉽게 말하면
점수가 클수록 좋은 시험에서 "작을수록 앞 순위"로 정렬하려고 점수에 마이너스를 붙여 놓은 것이다.

## 자세히
(pgvector README 직접 확인.)
```sql
SELECT (embedding <#> '[3,1,2]') * -1 AS inner_product FROM items;
SELECT 1 - (embedding <=> '[3,1,2]') AS cosine_similarity FROM items;
```
- `<#>`는 **음의 내적**. 정렬은 `ORDER BY embedding <#> q`(오름차순)로 하면 내적이 큰 순서가 된다.
- 연산자 클래스: `vector_ip_ops`.
- 코사인 유사도는 `1 - (embedding <=> q)`로 구한다(`<=>`는 코사인 **거리**).
- 임베딩 모델이 내적 기준으로 학습됐는지 코사인인지는 모델 문서를 확인한다(일반 원칙).

## 그림으로 보기
```mermaid
flowchart TD
  Q["질의 벡터"] --> N["&lt;#> 음의 내적"]
  N --> S["ORDER BY ASC = 내적 큰 순"]
  N --> R["* -1 = 실제 내적"]
```

## 예시
```sql
SELECT id, (embedding <#> $1) * -1 AS score FROM docs ORDER BY embedding <#> $1 LIMIT 5;
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| <#> | 음의 내적(거리처럼 작을수록 좋음) |
| <=> | 코사인 거리 |

## 더 읽을거리
- [GitHub: pgvector/pgvector](https://github.com/pgvector/pgvector) — README 직접 읽음.
