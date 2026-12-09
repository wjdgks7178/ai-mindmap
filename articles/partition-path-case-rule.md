# 파티션 경로 소문자 규칙

> Athena의 `MSCK REPAIR TABLE`로 파티션을 자동 등록하려면 **S3 경로의 파티션 키 이름을 소문자로** 써야 한다. `userId`처럼 카멜 케이스면 Glue 데이터 카탈로그에 파티션이 추가되지 않는다.

## 쉽게 말하면
도서 목록 등록 프로그램이 "dt" 이름표는 읽지만 "Dt"나 "userId"는 못 알아보는 것과 같다. 서가 이름표 대소문자가 틀리면 책이 있어도 목록에 안 올라가고, 조회하면 "없다"고 나온다.

## 자세히
(AWS Athena 사용자 가이드의 "Partition your data" 페이지를 직접 읽었다. MSCK REPAIR TABLE 전용 페이지는 열지 않아 에러 메시지 형태는 확인하지 못했다.)
- **문서의 규칙**: S3 경로는 카멜 케이스가 아닌 소문자여야 한다(예: `userid`, `userId` 아님). 카멜 케이스 경로면 `MSCK REPAIR TABLE`이 파티션을 Glue 데이터 카탈로그에 추가하지 않는다.
- **같이 지킬 규칙(같은 문서)**: Hive 스타일 `키=값` 경로일 것, 위치는 `s3://` 프로토콜(`s3a://`면 쿼리 실패), 서로 다른 테이블 데이터는 서로 다른 폴더 계층에 둘 것.
- **증상(일반 원칙)**: 명령은 성공처럼 보이는데 새 파티션이 목록에 없고, 조회하면 해당 날짜 결과가 0행이다. 오류가 안 보이므로 "조용한 누락"으로 분류된다.
- **예방**: ① 적재 도구의 경로 생성 코드에서 키 이름을 상수 소문자로 고정 ② 적재 후 `SHOW PARTITIONS`로 기대 파티션이 있는지 점검 ③ [행 수·최신성 검사](#s3-file-freshness-check)로 새 데이터가 조회되는지 확인.
- **바로잡기**: 경로 이름을 소문자로 바꿔 다시 쓰거나(S3는 이름 변경이 복사+삭제), 비 Hive 방식으로 [수동 등록](#non-hive-partition-add)한다.

## 그림으로 보기
```mermaid
flowchart TD
  P["s3://bucket/tbl/userId=1/"] --> M["MSCK REPAIR TABLE"]
  M --> X["파티션 추가 안 됨"]
  P2["s3://bucket/tbl/userid=1/"] --> M2["MSCK REPAIR TABLE"]
  M2 --> OK["파티션 등록됨"]
```
```mermaid
flowchart LR
  A["적재 후"] --> B["SHOW PARTITIONS로 확인"]
  B --> C{"기대 파티션 존재?"}
  C -->|"아니오"| D["경로 대소문자 점검"]
```

## 예시
- 앱이 `s3://logs/events/eventDate=2026-12-09/`로 쓰면 MSCK가 등록하지 않음 → 키를 `eventdate`로 고쳐 쓰도록 적재 코드를 수정.
- 교육 소재: 같은 데이터를 대소문자만 다르게 두 경로로 올려 놓고 어느 쪽이 등록되는지 확인하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 소문자 경로 규칙 | MSCK 자동 등록의 전제 조건 |
| [MSCK REPAIR TABLE](#msck-repair-table) | 이 규칙이 적용되는 명령 |
| [Hive 스타일 파티셔닝](#hive-style-partitioning) | `키=값` 형식 자체 규칙 |
| [비 Hive 파티션 수동 등록](#non-hive-partition-add) | 이름 규칙에서 자유로운 대안 |

## 더 읽을거리
- [AWS Athena: Partition your data](https://docs.aws.amazon.com/athena/latest/ug/partitions.html) — 소문자 경로 규칙과 MSCK 한계(직접 읽음).
