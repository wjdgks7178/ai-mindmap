# S3 파일 최신성 검사

> S3에 쌓이는 데이터 파일이 제때 도착했는지 **파일의 마지막 수정 시각**으로 확인하는 검사다. AWS Glue Data Quality에서는 `FileFreshness` 규칙을 쓰거나, 수정 시각을 열로 만들어 `DataFreshness`로 검사한다.

## 쉽게 말하면
편의점에 매일 아침 새 도시락이 들어오는지 확인할 때 도시락 안의 내용(값)을 뜯어 보지 않고 "입고 시각 스티커"만 본다. 24시간 안에 들어온 상자가 있으면 정상, 없으면 배송이 끊겼다는 경보다.

## 자세히
(AWS Glue 문서의 `FileFreshness`와 `DataFreshness` 규칙 페이지를 직접 읽었다.)
- **FileFreshness**: 파일 또는 폴더 전체의 최종 수정 시각으로 최신성을 확인한다. 예: `FileFreshness "s3://bucket/…/tickets/tickets.parquet" > (now() - 24 hours)`. 폴더를 지정하면 폴더 안 모든 파일이 조건을 만족해야 통과한다.
- **비율 허용**: `with threshold > 0.1`처럼 폴더 내 파일의 일부만 조건을 만족해도 통과시킬 수 있다.
- **시간 표현**: 일·시간·분 단위, `"9:30 AM"`/`"21:45"` 같은 시각, `"2024-01-01"` 같은 날짜 지원. 시각은 기본 UTC이며 `timeZone = "Asia/Seoul"` 같은 옵션으로 바꾼다. 날짜는 UTC 00:00 기준이다.
- **태그**: `recentFiles = 1`(가장 최근 파일만), `uriRegex`(Glue 5.0 이상, 경로 정규식 필터), `filterOrder`(필터 적용 순서; 기본은 recentFiles 먼저라 최신 파일이 패턴과 안 맞으면 대상이 0개가 될 수 있다), `failFast = "true"`(첫 실패에서 바로 종료).
- **경로 생략**: `FileFreshness > (now() - 24 hours)`처럼 경로를 안 쓰면 데이터프레임을 채운 폴더·파일을 자동으로 찾는다. S3 또는 S3 기반 카탈로그 테이블만 되고, ETL에서 S3/카탈로그 노드 바로 뒤에 `EvaluateDataQuality`가 있어야 하며 Interactive Sessions에서는 안 된다(실패 시 `Unable to parse file path from DataFrame`).
- **열 방식 대안**: `df["_metadata.file_modification_time"]`를 `file_ts` 열로 만들어 `DataFreshness "file_ts" < 24 hours`로 검사하는 방법이 문서에 있다.
- **주의(일반 원칙)**: 수정 시각은 "파일이 올라온 시점"이지 "데이터가 만들어진 시점"이 아니다. 늦게 재업로드한 옛 데이터도 신선해 보인다.

## 그림으로 보기
```mermaid
flowchart LR
  S3["S3 폴더"] --> M["파일 수정 시각"]
  M --> R{"now 기준<br/>24시간 이내?"}
  R -->|"예"| OK["통과"]
  R -->|"아니오"| ALERT["파이프라인 지연 경보"]
```
```mermaid
flowchart TD
  F["recentFiles 먼저"] --> U["uriRegex 나중"]
  F2["filterOrder로 순서 바꿈"] --> U2["uriRegex 먼저 → recentFiles"]
```

## 예시
- 매일 새벽 들어오는 주문 CSV: `FileFreshness "s3://shop-raw/orders/" > (now() - 24 hours) with uriRegex = "\.csv$"`.
- 한국 시간 오전 9시 이후 도착 확인: `> "09:00" with timeZone = "Asia/Seoul"`.
- 교육 소재: 파일 도착 지연을 "공급망 입고 지연"에 비유해 최신성 규칙 설계 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FileFreshness | 파일 수정 시각 기준 |
| DataFreshness | 날짜 열의 값 기준 |
| [테이블 최신성 vs 행 최신성](#table-level-freshness-vs-row-level) | 테이블 단위와 행 단위의 차이 |
| [DQDL NULL 처리](#dqdl-null-handling) | DataFreshness는 널 행에서 실패 |

## 더 읽을거리
- [AWS Glue FileFreshness](https://docs.aws.amazon.com/glue/latest/dg/dqdl-rule-types-FileFreshness.html) — 문법·태그·시간대(직접 읽음).
- [AWS Glue DataFreshness](https://docs.aws.amazon.com/glue/latest/dg/dqdl-rule-types-DataFreshness.html) — S3 수정 시각을 열로 쓰는 방법(직접 읽음).
