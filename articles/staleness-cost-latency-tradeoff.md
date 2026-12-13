# 최신성 vs 비용·지연

> 구체화 뷰의 `max_staleness`를 **늘리면 쿼리가 싸고 빨라지지만 결과가 낡고, 줄이면 신선하지만 비용과 지연이 늘어난다.** 그래서 "이 화면은 몇 시간까지 늦어도 되는가?"를 먼저 정하는 것이 설계의 출발점이다.

## 쉽게 말하면
식당의 "오늘의 반찬"을 생각하면 된다. 손님이 올 때마다 새로 만들면 항상 따뜻하지만 주방이 바쁘고 손님이 기다린다. 한 시간에 한 번 만들어 두면 바로 나가지만 식은 반찬이 나갈 수 있다. 어느 쪽이 맞는지는 손님이 "바로 만든 맛"을 얼마나 원하느냐에 달렸다.

## 자세히
(BigQuery 공식 문서 "Introduction to materialized views"와 "Create materialized views"를 2026-12-13에 직접 읽었다. 이 절충 구조는 BigQuery 기준이며, 다른 엔진은 옵션 이름과 동작이 다르다.)
- **간격 안(싸고 빠름)**: 마지막 갱신이 `max_staleness` 안이면 기본 테이블을 읽지 않고 뷰에서 바로 답한다. 예: 간격 4시간, 2시간 전 갱신.
- **간격 밖(비싸고 느림)**: 뷰와 "마지막 갱신 이후 기본 테이블 변경분"을 합쳐 답한다. 읽는 양이 늘어 비용과 지연이 커진다. 문서의 예: 간격 4시간, 7시간 전 갱신.
- **비용은 두 군데서 난다(Intro 문서)**: ① 뷰를 **조회**할 때 ② 뷰를 **유지**(갱신)할 때. 자동 갱신 비용은 뷰가 있는 프로젝트에 청구된다. 갱신을 자주 하면 유지비가 늘고, 드물게 하면 조회 때 변경분을 합치는 비용이 늘 수 있다.
- **허용 범위**: `max_staleness`는 30분~3일(포함)이다(Intro 문서 제약 항목). 3일 넘게 갱신이 없으면 스트리밍 데이터 때문에 쿼리가 실패할 수 있어 최소 3일에 한 번은 갱신하라고 한다(생성 문서).
- **둘을 맞추는 법(문서의 권고)**: 갱신이 간격 안에 끝나도록 `refresh_interval_minutes`를 정한다. 갱신에 1시간 걸리고 성장 여유 1시간이면 갱신 주기 120분, `max_staleness` 4시간.
- **비증분 뷰는 더 민감하다**: 비증분(non-incremental) 뷰는 갱신 때마다 전체 쿼리를 다시 돌리고 `max_staleness`가 필수이며, 간격을 넘으면 기본 테이블을 읽는다. 증분 뷰는 변경분만 합쳐 항상 최신 결과를 줄 수 있다.
- **결정 순서(일반 원칙, 이 지도의 정리)**: ① 화면·보고서가 허용하는 지연을 비즈니스 쪽에 묻는다 ② 그 값보다 작은 `max_staleness`를 잡는다 ③ 갱신 소요 시간을 재고 갱신 주기를 정한다 ④ 청구서(조회 vs 갱신 비용)를 보고 조정한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["max_staleness 늘림"] --> B["기본 테이블 읽기 감소"]
  B --> C["비용·지연 감소"]
  A --> D["결과가 더 낡음"]
  E["max_staleness 줄임"] --> F["변경분 합치기 증가"]
  F --> G["비용·지연 증가"]
  E --> H["결과가 더 신선"]
```
```mermaid
flowchart TD
  Q["허용 지연은?"] --> S1["수 분 이내 필수"]
  Q --> S2["몇 시간 괜찮음"]
  S1 --> R1["증분 뷰 또는 논리 뷰"]
  S2 --> R2["max_staleness 길게<br/>+ 갱신 주기 맞춤"]
```

## 예시
```sql
CREATE MATERIALIZED VIEW my_dataset.daily_sales_mv
OPTIONS (enable_refresh = true,
         refresh_interval_minutes = 120,
         max_staleness = INTERVAL "4:0:0" HOUR TO SECOND)
AS SELECT DATE(ts) AS d, SUM(amount) AS total
   FROM my_dataset.sales GROUP BY d;
```
- 경영진 아침 대시보드는 4시간 지연이 괜찮아 이렇게 두고, 실시간 재고 화면은 허용 지연이 짧아 뷰를 쓰지 않거나 증분 뷰로 간다.
- 교육 소재: "우리 팀 보고서가 허용하는 지연 시간"을 부서별로 적어 보고 비용과 맞바꿔 보는 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [허용 최신성 지연](#max-staleness) | 옵션 자체의 정의와 문법 |
| 갱신 주기(`refresh_interval_minutes`) | 얼마나 자주 새로 만드는가. 허용 지연보다 짧아야 함 |
| [구체화 뷰](#materialized-view) | 결과를 저장해 두는 뷰 전체 개념 |
| [논리 뷰](#logical-view-definition-only) | 저장 없이 조회 때마다 계산. 항상 최신, 비용은 매번 |

## 더 읽을거리
- [Introduction to materialized views (Google Cloud)](https://cloud.google.com/bigquery/docs/materialized-views-intro) — 비용 구조, 30분~3일 제약, 증분/비증분 비교.
- [Create materialized views (Google Cloud)](https://cloud.google.com/bigquery/docs/materialized-views-create) — max_staleness 동작과 갱신 주기 권고, 3일 제한.
