# 검색 재현율 측정법

> 근사 검색의 **재현율(recall)** 은 정확 검색의 상위 k 결과 중 근사 검색이 얼마나 찾았는지로 잰다. 인덱스 설정이 적절한지 보는 기준이다.

## 쉽게 말하면
정답 목록(정확 검색)을 알고 있을 때, 지름길(근사 검색)로 찾은 결과가 정답 목록의 몇 %를 맞혔는지 세는 것이다.

## 자세히
(pgvector README는 "정확 검색"과 "근사 인덱스" 개념과 설정(probes·ef_search)을 설명하고 재현율 측정 절차는 직접 제시하지 않는다. 아래는 일반 방법이다.)
- 방법: ① 샘플 질의 N개 ② 인덱스를 끈 상태(전체 스캔)로 정확한 상위 k ③ 인덱스를 켠 상태의 상위 k ④ 겹치는 개수 / k의 평균 = recall@k.
- pgvector에서는 `SET enable_indexscan = off`(또는 인덱스 없는 복제 테이블)로 정확 결과를 얻는 방식이 쓰인다(일반 관행, 이 글에서 문서로 확인하지 않음).
- 튜닝: recall이 낮으면 `hnsw.ef_search`나 `ivfflat.probes`를 올리고 지연을 같이 본다.

## 그림으로 보기
```mermaid
flowchart TD
  Q["샘플 질의"] --> E["정확 상위 k"]
  Q --> A["근사 상위 k"]
  E --> R["겹침/k = recall@k"]
  A --> R
```

## 예시
질의 200개로 recall@10을 측정해 0.95 이상이 되도록 ef_search를 조정(목표값은 예시).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| recall | 정확 결과와의 일치율 |
| 지연 | 응답 시간 |

## 더 읽을거리
- [GitHub: pgvector/pgvector](https://github.com/pgvector/pgvector) — README 직접 읽음.
