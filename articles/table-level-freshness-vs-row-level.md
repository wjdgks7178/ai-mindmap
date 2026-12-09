# 테이블 최신성 vs 행 최신성

> 최신성은 두 층으로 잴 수 있다. **테이블 수준**은 "가장 최근 행이 얼마나 오래됐나(마지막 적재가 언제인가)", **행 수준**은 "모든 행이 각각 허용 나이 안에 있나"를 묻는다. 같은 데이터가 한쪽은 통과, 한쪽은 실패할 수 있다.

## 쉽게 말하면
냉장고를 점검할 때 "오늘 장을 본 적이 있나?"(가장 최근 입고 시각)와 "냉장고 안의 모든 우유가 유통기한 안인가?"(품목별 나이)는 다른 질문이다. 어제 장을 봤어도 3주 된 우유가 섞여 있을 수 있다.

## 자세히
(dbt 문서의 소스 최신성 페이지와 AWS Glue의 `DataFreshness` 규칙 페이지를 직접 읽었다.)
- **테이블 수준: dbt source freshness**. `loaded_at_field`(적재 시각 열)의 `max` 값과 현재 시각의 차이 `snapshotted_at - max_loaded_at`를 `warn_after`·`error_after`와 비교한다. 단위는 `minute`·`hour`·`day`. 열을 안 정하면 어댑터가 지원할 때 웨어하우스 메타데이터를 읽는다. 소스에 건 설정은 테이블이 상속하고, 테이블에서 덮어쓸 수 있으며 `freshness: null`로 제외한다. 큰 테이블엔 `filter`로 스캔량을 줄이고, BigQuery 와일드카드 테이블(`events_*`)은 메타데이터 방식이 불안정하다고 문서가 경고한다.
- **행 수준: Glue `DataFreshness`**. `DataFreshness "Order_Date" <= 24 hours`처럼 날짜 열 값과 현재 시각의 차이를 **행마다** 평가한다. 널 행은 실패하며, 실패 이유는 `80.00 % of rows passed the threshold` 같은 비율로 나온다. 널을 허용하려면 `(DataFreshness "Order_Date" <= 24 hours) OR (ColumnValues "Order_Date" = NULL)`로 쓴다.
- **차이의 핵심(일반 원칙)**: 테이블 수준은 최댓값 하나만 보므로 오래된 행이 섞여도 못 잡는다. 행 수준은 오래된 행 비율을 알려 주지만 스캔 비용이 더 크다. 적재 지연 감시는 테이블 수준, 재처리·역분 데이터 점검은 행 수준이 적합하다.
- **함께 쓰기**: 테이블 수준 경보로 "파이프라인이 멈췄나"를, 행 수준 규칙으로 "허용 나이를 넘는 레코드가 있나"를 본다.

## 그림으로 보기
```mermaid
flowchart LR
  T["테이블"] --> A["max 적재 시각 하나"]
  A --> B{"now와의 차이<br/>임계 이내?"}
  T --> C["행마다 날짜 열"]
  C --> D{"각 행 나이<br/>임계 이내?"}
  D --> E["통과 비율 보고"]
```
```mermaid
flowchart TD
  X["어제 입고 + 3주 전 행 섞임"] --> Y["테이블 수준: 통과"]
  X --> Z["행 수준: 일부 실패"]
```

## 예시
- 주문 테이블이 오늘 새벽에 적재됐다 → dbt freshness 통과. 그러나 `Order_Date`가 5일 전인 행이 20% → Glue `DataFreshness "Order_Date" <= 24 hours`는 80% 통과로 표시.
- 교육 소재: 같은 표로 두 방식의 판정을 손으로 계산해 "무엇을 놓치나" 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 테이블 수준(dbt) | 가장 최근 행의 나이 하나 |
| 행 수준(Glue DataFreshness) | 모든 행의 나이 분포 |
| [S3 파일 최신성 검사](#s3-file-freshness-check) | 파일 수정 시각 기준 |
| [DQDL NULL 처리](#dqdl-null-handling) | 행 수준에서 널 행 처리 |

## 더 읽을거리
- [dbt: source freshness](https://docs.getdbt.com/reference/resource-properties/freshness) — loaded_at_field·warn_after·error_after(직접 읽음).
- [AWS Glue DataFreshness](https://docs.aws.amazon.com/glue/latest/dg/dqdl-rule-types-DataFreshness.html) — 행 수준 규칙과 널 동작(직접 읽음).
