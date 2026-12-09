# 비 Hive 파티션 수동 등록

> 폴더 구조가 `2015/01/01/`처럼 **`키=값` 형식이 아니면** `MSCK REPAIR TABLE`로 자동 등록되지 않으므로, `ALTER TABLE ADD PARTITION`으로 **파티션 값과 S3 경로를 직접 짝지어** 등록한다.

## 쉽게 말하면
서가에 "dt=2026-12-09"라고 이름표가 붙어 있으면 사서가 자동으로 목록에 올리지만, 서가에 "2026/12/09"라고만 적혀 있으면 "이 서가는 12월 9일자"라고 사람이 직접 목록에 적어 줘야 한다.

## 자세히
(AWS Athena 사용자 가이드의 "Partition your data" 페이지를 직접 읽었다. ALTER TABLE ADD PARTITION 전용 페이지는 열지 않았다.)
- **언제 쓰나**: CloudTrail 로그나 Firehose 전송 스트림처럼 날짜 부분을 `data/2021/01/26/us/6fc7845e.json` 식 별도 경로 요소로 쓰는 비 Hive 방식일 때. 문서는 이런 파티션은 수동 추가하라고 한다.
- **문법(문서 예)**:
  ```sql
  ALTER TABLE elb_logs_raw_native_part ADD PARTITION (dt='2015-01-01')
  location 's3://athena-examples-us-west-1/elb/plaintext/2015/01/01/'
  ```
  S3 폴더마다 별도 파티션 열이 필요하지는 않고, **파티션 키 값은 S3 키와 달라도 된다**(`2015/01/01` 경로에 `dt='2015-01-01'`을 붙임).
- **중복 오류**: 이미 있는 파티션이면 `Partition already exists` 오류가 나며 `IF NOT EXISTS` 절로 피할 수 있다. 제거는 `ALTER TABLE DROP PARTITION`.
- **자동화(문서 언급)**: JDBC 드라이버로 파티션 추가를 자동화할 수 있고, CTAS·INSERT INTO로 데이터셋을 파티션할 수 있다.
- **운영 부담(일반 원칙)**: 하루 한 파티션이라면 스크립트로 매일 한 줄 실행하면 되지만 시간·시간대 단위로 쌓이면 수가 늘어난다. 구조가 미리 알려져 있으면 [파티션 프로젝션](#partition-projection)이 더 낫다.

## 그림으로 보기
```mermaid
flowchart LR
  P["S3: elb/plaintext/2015/01/01/"] --> A["ALTER TABLE ADD PARTITION<br/>dt='2015-01-01'"]
  A --> C["카탈로그에 등록"]
  C --> Q["WHERE dt = '2015-01-01'"]
```
```mermaid
flowchart TD
  X["경로 형식"] --> H["dt=2015-01-01/ → MSCK"]
  X --> N["2015/01/01/ → ADD PARTITION"]
```

## 예시
- ELB 로그가 `elb/plaintext/2015/01/01/`에 있다면 날짜가 바뀔 때마다 `ADD PARTITION IF NOT EXISTS (dt='2015-01-02') LOCATION '.../2015/01/02/'`를 실행하는 작은 스크립트를 일 1회 돌린다.
- 교육 소재: 같은 데이터를 Hive 스타일과 비 Hive 스타일 두 폴더에 두고 각각 어떤 명령으로 등록되는지 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ADD PARTITION | 값-경로를 직접 지정, 어떤 구조든 가능 |
| [MSCK REPAIR TABLE](#msck-repair-table) | Hive 스타일만, 일괄 등록 |
| [파티션 프로젝션](#partition-projection) | 등록 없이 계산 |

## 더 읽을거리
- [AWS Athena: Partition your data](https://docs.aws.amazon.com/athena/latest/ug/partitions.html) — 비 Hive 시나리오와 ADD PARTITION 예(직접 읽음).
