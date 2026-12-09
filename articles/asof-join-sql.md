# ASOF 조인 SQL

> 각 행에 대해 "그 시각 이전(또는 같은 시각)의 가장 가까운 값" 하나를 붙이는 조인. 예측·사건 시점에 알 수 있던 최신 특징을 SQL 한 줄로 붙일 때 쓴다.

## 쉽게 말하면
"3월 10일 오전 9시 시점의 환율은?"이라고 물으면 정확히 9시 기록이 없어도 9시 이전 가장 최근 기록을 답한다. ASOF 조인은 모든 행에 대해 이 질문을 한꺼번에 해 준다. 미래의 값은 절대 가져오지 않는다.

## 자세히
- **동작**: DuckDB 문서(2026-12 열람)에 따르면 ASOF JOIN은 왼쪽 행마다 오른쪽 행을 최대 하나, 보통 주어진 시각 이전·같은 시각의 가장 최근 값과 짝짓는다.
- **기본 문법**:
```sql
SELECT h.ticker, h.when, price * shares AS value
FROM holdings h
ASOF JOIN prices p
  ON h.ticker = p.ticker
 AND h.when >= p.when;
```
  `h.when >= p.when`은 가격 시각이 보유 시각 이전이라는 뜻이고, 그중 가장 가까운 가격을 고른다.
- **INNER vs LEFT**: 기본(inner)은 짝이 없는 행을 버린다(예: 가격 데이터보다 이른 보유 기록). `ASOF LEFT JOIN`은 왼쪽 행을 모두 남기고 짝이 없으면 NULL을 채운다.
- **USING 축약**: `ASOF JOIN prices p USING (ticker, "when")`처럼 쓸 수 있다. 제약: 부등호 조건이 마지막 필드여야 하고 `>=`여야 한다. USING을 쓰면 공통 열이 왼쪽 값으로 한 번만 나오므로 `SELECT *`로는 짝지어진 가격 시각이 안 보인다. 두 시각을 모두 보려면 열을 명시한다.
- **ML 활용(일반 설명)**: 라벨 테이블(예측 시점)을 왼쪽, 특징 이력 테이블(변경 시각)을 오른쪽에 두면 시점 누수 없이 학습 데이터를 만든다([포인트 인 타임 조인](#point-in-time-join)). 엔진마다 이름·문법이 다르다(DuckDB, Snowflake, ClickHouse, pandas `merge_asof` 등 — 여기서는 DuckDB만 확인했다).
- **주의**: ① 너무 오래된 값까지 붙지 않도록 [룩백 윈도우](#lookback-window)를 둔다. ② 오른쪽 시각이 이벤트 시각인지 적재 시각인지 정해야 한다([원천 지연](#source-delay)). ③ 같은 시각 값이 여럿이면 어느 것이 선택될지 정렬 기준을 정의한다.

## 그림으로 보기
```mermaid
flowchart LR
A["왼쪽 행 시각 t"] --> B["오른쪽에서 시각 ≤ t 후보"]
B --> C["가장 가까운 한 행 선택"]
C --> D["조인 결과"]
B -->|"후보 없음"| E["inner: 행 제거 / LEFT: NULL"]
```

## 예시
```sql
-- 라벨(예측 시각)에 그 시점까지의 최신 신용 점수 붙이기
SELECT l.user_id, l.pred_time, s.score
FROM labels l
ASOF LEFT JOIN score_history s
  ON l.user_id = s.user_id
 AND l.pred_time >= s.updated_at;
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ASOF JOIN | 시각 이전 가장 가까운 한 행 |
| 일반 등치 조인 | 시각이 정확히 같아야 짝지어짐 |
| 범위 조인 | 조건에 맞는 모든 행이 붙어 행이 늘어남 |
| [룩백 윈도우](#lookback-window) | ASOF가 가져올 수 있는 과거의 한도 |

## 더 읽을거리
- [DuckDB: AsOf Join](https://duckdb.org/docs/2.0/guides/sql_features/asof_join.html) — 문법, LEFT ASOF, USING 제약과 예시
