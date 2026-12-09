# MSCK REPAIR TABLE

> Amazon Athena에서 **Hive 스타일(`키=값`) 폴더 구조로 쌓인 S3 데이터의 새 파티션을 테이블에 한꺼번에 등록**하는 명령이다. 폴더를 스캔해 빠진 파티션을 카탈로그에 추가한다.

## 쉽게 말하면
도서관에 새 책이 `2026-12-09` 서가에 들어왔어도 도서 목록(카탈로그)에 올리지 않으면 검색에 안 나온다. MSCK REPAIR TABLE은 사서가 서가를 한 바퀴 돌며 목록에 빠진 서가를 한꺼번에 등록하는 작업이다.

## 자세히
(AWS Athena 사용자 가이드의 "Partition your data" 페이지를 직접 읽었다. MSCK REPAIR TABLE 전용 페이지는 열지 않았다.)
- **적용 조건**: Hive 스타일 파티션, 즉 경로에 `country=us/`, `year=2021/month=01/day=26/`처럼 키와 값이 등호로 묶인 구조에서만 동작한다. 새 Hive 파티션을 테이블에 올릴 때 이 명령을 쓴다.
- **사용 순서**: ① `PARTITIONED BY (dt string)`을 붙여 `CREATE EXTERNAL TABLE`로 테이블을 만들고 `LOCATION`에 루트 경로 지정 ② `MSCK REPAIR TABLE impressions` 실행 ③ 파티션 열을 `WHERE`에 써서 조회(예: `WHERE dt >= '2009-04-12-13-00'`). 문서의 예는 `dt=2009-04-12-13-00/`처럼 날짜·시·분 단위 폴더다.
- **주의점(문서)**:
  - 위치는 `s3://` 프로토콜이어야 한다. `s3a://`면 명령 실행 때 쿼리가 실패한다.
  - S3 경로는 카멜 케이스가 아닌 **소문자**여야 한다(`userid`, `userId` 아님). 카멜 케이스면 Glue 데이터 카탈로그에 파티션이 추가되지 않는다([파티션 경로 소문자 규칙](#partition-path-case-rule)).
  - 폴더와 하위 폴더를 모두 스캔하므로 서로 다른 테이블의 데이터는 서로 다른 폴더 계층에 둬야 한다. 테이블 1이 `s3://bucket1`, 테이블 2가 `s3://bucket1/table-2-data`에 있고 둘 다 문자열로 파티션되면 테이블 2의 파티션이 테이블 1에 등록된다.
- **한계**: Hive 스타일이 아니면 쓸 수 없고([비 Hive 파티션 수동 등록](#non-hive-partition-add)), 파티션이 매우 많으면 스캔이 길어진다. 구조가 미리 알려진 경우 [파티션 프로젝션](#partition-projection)으로 등록 자체를 없앨 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  S["S3 폴더<br/>dt=2026-12-09/"] --> M["MSCK REPAIR TABLE"]
  M --> C["Glue 카탈로그에 파티션 등록"]
  C --> Q["WHERE dt = ... 조회"]
```
```mermaid
flowchart TD
  A{"경로가 key=value?"} -->|"예"| B["MSCK REPAIR TABLE"]
  A -->|"아니오 2026/12/09"| C["ALTER TABLE ADD PARTITION"]
```

## 예시
- 매일 새벽 `s3://logs/app/dt=2026-12-09/`에 로그가 쌓이면, 적재 후 `MSCK REPAIR TABLE app_logs`를 실행해 그날 파티션을 등록하고 `WHERE dt='2026-12-09'`로 조회.
- 교육 소재: 폴더 이름을 `Dt=...`로 대문자로 만들어 등록되는지 실험해 보고 소문자 규칙을 체험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MSCK REPAIR TABLE | Hive 스타일 파티션 일괄 등록 |
| [ALTER TABLE ADD PARTITION](#non-hive-partition-add) | 경로를 하나씩 수동 등록, 비 Hive도 가능 |
| [파티션 프로젝션](#partition-projection) | 등록 없이 설정으로 파티션 계산 |
| [Hive 스타일 파티셔닝](#hive-style-partitioning) | 이 명령이 요구하는 폴더 규칙 |

## 더 읽을거리
- [AWS Athena: Partition your data](https://docs.aws.amazon.com/athena/latest/ug/partitions.html) — Hive 스타일과 MSCK 제한(직접 읽음).
