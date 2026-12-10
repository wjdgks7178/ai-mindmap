# OPTIMIZE FULL

> Databricks Liquid Clustering에서 **이미 쌓인 데이터 전체를 현재 클러스터링 키 기준으로 다시 정리**하는 명령. DBR 16.0 이상.

## 쉽게 말하면
도서관이 책 분류 기준을 바꿨다면 새로 들어오는 책만 새 기준으로 꽂아서는 안 된다. 서가 전체를 한 번 다시 정리해야 한다. 그 "전체 재정리"가 `OPTIMIZE FULL`이다. 평소의 `OPTIMIZE`는 새로 들어온 책만 정리하는 증분 작업이다.

## 자세히
(Databricks 공식 문서의 Liquid Clustering 페이지를 직접 읽었다.)
- 문법: `OPTIMIZE table_name FULL;` — 클러스터링을 새로 켜거나 키를 바꾼 뒤 기존 데이터를 재클러스터링한다. 큰 테이블에서는 **몇 시간** 걸릴 수 있다.
- 범위 지정: `OPTIMIZE table_name FULL WHERE <조건>;` (DBR 18.1+). 예: `OPTIMIZE events FULL WHERE event_date >= '2025-01-01';`
- 이미 현재 키로 클러스터링된 파일은 다시 쓰지 않는다.
- 일반 `OPTIMIZE`는 증분이라 새 데이터 위주로 처리한다.
- 비용 감각: 재작성 때문에 컴퓨트·스토리지 I/O가 크다. 키를 자주 바꾸지 않는 편이 좋다.

## 그림으로 보기
```mermaid
flowchart LR
  A["클러스터링 키 변경"] --> B["새 데이터만 새 키 적용"]
  A --> C["OPTIMIZE FULL"]
  C --> D["기존 데이터까지 전부 재배치"]
  B --> E["옛 데이터는 옛 배치로 남음"]
```

## 예시
```sql
ALTER TABLE events CLUSTER BY (event_date, user_id);
OPTIMIZE events FULL;
```
최근 데이터만 자주 조회한다면 `WHERE`로 최근 구간만 먼저 재정리해 비용을 줄인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| OPTIMIZE | 증분 정리 |
| OPTIMIZE FULL | 기존 데이터까지 전체 재클러스터링 |
| [Liquid Clustering](#liquid-clustering) | 이 명령이 속한 기능 |

## 더 읽을거리
- [Databricks: Liquid clustering](https://docs.databricks.com/aws/en/delta/clustering) — 직접 읽음.
