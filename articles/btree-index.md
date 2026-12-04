# B-tree 인덱스

> 데이터를 정렬된 균형 트리 구조로 유지해 같음·범위 조건 검색과 정렬을 빠르게 해 주는 가장 기본적인 데이터베이스 인덱스. PostgreSQL을 포함해 대부분의 DB에서 `CREATE INDEX`의 기본값이다.

## 쉽게 말하면
사전의 가나다 순 정렬과 같다. "김"으로 시작하는 단어를 찾을 때 첫 쪽부터 읽지 않고 'ㄱ' 구간으로 바로 펼쳐 이웃 단어들까지 따라 읽는다. 순서가 있으니 "김~박 사이"처럼 범위도 쉽다. 하지만 "…씨"로 끝나는 단어는 정렬로 찾을 수 없어 전부 읽어야 한다.

## 자세히
(출처: PostgreSQL 공식 문서 "Index Types"를 열어 확인, SQLite 결과는 이 세션에서 직접 실행(SQLite 3.53.1), 2026-12-04.)
- **기본값(PostgreSQL)**: `CREATE INDEX`는 따로 지정하지 않으면 B-tree를 만든다. 정렬 가능한 데이터의 **같음·범위** 질의를 처리한다.
- **지원 연산자**: `<`, `<=`, `=`, `>=`, `>`. 이들로 만든 `BETWEEN`·`IN`, 그리고 `IS NULL`·`IS NOT NULL`도 B-tree 검색을 쓸 수 있다.
- **패턴 매칭**: 시작 부분이 상수로 고정된 패턴(`col LIKE 'foo%'`, `col ~ '^foo'`)은 B-tree를 쓸 수 있지만 `col LIKE '%bar'`처럼 앞이 열린 패턴은 쓸 수 없다. C 로캘이 아니면 특별한 연산자 클래스가 필요하다(문서 11.10절).
- **정렬 활용**: B-tree는 행을 정렬된 순서로 돌려줄 수 있어 `ORDER BY`에 도움이 된다. 스캔 뒤 정렬보다 항상 빠르진 않지만 자주 유리하다.
- **다른 인덱스 유형(문서, 한 줄)**: Hash(`=`만, 32비트 해시), GiST(기하·최근접 이웃 등 일반 틀), SP-GiST(쿼드트리·k-d 트리 등 비균형 구조), GIN(배열 같은 다중 값 역인덱스), BRIN(블록 범위별 최솟값·최댓값, 값이 물리 순서와 상관될 때).
- **직접 확인(SQLite, 2만 행 `name` 컬럼 인덱스)**: `name='name00042'`는 `SEARCH t USING COVERING INDEX idx_name (name=?)`로 인덱스 사용, `name LIKE '%0042'`(앞이 열린 패턴)는 `SCAN t`로 전체 스캔. (SQLite의 `LIKE '접두어%'` 최적화는 설정에 따라 달라져 이 실험에서는 인덱스가 쓰이지 않았다 — DB마다 규칙이 다르니 `EXPLAIN`으로 확인한다, [EXPLAIN 쿼리 계획](#explain-query-plan).)
- **비용**: 인덱스는 읽기를 빠르게 하는 대신 쓰기와 저장 공간 비용이 든다([인덱스의 쓰기 비용](#index-write-overhead)).

## 그림으로 보기
```mermaid
flowchart TD
  R["루트 노드"] --> I1["내부 노드 A~M"]
  R --> I2["내부 노드 N~Z"]
  I1 --> L1["리프: 정렬된 키 → 행 위치"]
  I2 --> L2["리프: 정렬된 키 → 행 위치"]
  L1 -.->|"이웃 리프 연결: 범위 검색"| L2
```
```mermaid
flowchart LR
  Y1["= · < · > · BETWEEN · IN · IS NULL"] --> OK["B-tree 사용 가능"]
  Y2["LIKE 'foo%' (앞이 고정)"] --> OK
  N1["LIKE '%bar' (앞이 열림)"] --> NO["전체 스캔"]
```

## 예시
```sql
CREATE INDEX idx_orders_customer ON orders (customer_id);          -- B-tree(기본)
SELECT * FROM orders WHERE customer_id BETWEEN 100 AND 200;        -- 범위: 인덱스 활용
SELECT * FROM orders ORDER BY customer_id LIMIT 20;                -- 정렬: 인덱스 활용 가능
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| B-tree | 같음·범위·정렬, 기본값 |
| Hash 인덱스 | `=`만 |
| GIN | 배열·전문 검색 같은 다중 값 |
| [EXPLAIN 쿼리 계획](#explain-query-plan) | 인덱스가 실제로 쓰이는지 확인 |

## 더 읽을거리
- [Index Types (PostgreSQL Docs)](https://www.postgresql.org/docs/current/indexes-types.html) — B-tree 연산자·패턴·정렬, 다른 유형(열어서 확인).
