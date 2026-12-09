# 파티션 인덱스

> **파티션 인덱스**는 AWS Glue 데이터 카탈로그에서 파티션이 수십만 개로 늘었을 때, `GetPartitions` 요청이 **모든 파티션을 불러오지 않고 조건에 맞는 일부만** 가져오게 하는 색인이다.

## 쉽게 말하면
도서관에 책 수십만 권이 있는데 색인 카드가 없다면 "미국·신발·2018년 이후" 책을 찾을 때 전 서가를 뒤진다. 나라 → 분류 → 연도 순서로 카드 색인을 만들어 두면 해당 구역으로 바로 간다. 단, 색인은 맨 앞 기준(나라)을 말해야만 쓸 수 있다.

## 자세히
(AWS Glue 개발자 가이드의 "Creating partition indexes" 페이지를 직접 읽었다. Athena의 파티션 개수 한계는 앞서 읽은 Athena 파티션 문서에 따른다.)
- **왜 필요한가**: 인덱스가 없으면 Glue는 테이블의 모든 파티션을 불러온 뒤 요청 표현식으로 걸러 낸다. 파티션이 늘수록 질의가 느려진다. Athena 문서는 Glue 테이블이 1,000만 파티션까지 질의 가능해도 한 번의 스캔에서 100만 개를 넘게 읽지 못해 이런 경우 인덱스가 도움이 된다고 한다.
- **정의**: 테이블에 이미 있는 파티션 키의 순열 중 일부를 인덱스로 만든다. `sales_data`(Country, Category, Year, Month, creationDate)라면 (country, category, year), (country), (category, country, year, month) 등이 가능하다. 값은 만든 순서대로 이어 붙여 색인되고 파티션이 추가될 때마다 함께 갱신된다.
- **지원 자료형**: 문자열(string·char·varchar), 숫자(int·bigint·long·tinyint·smallint), 날짜(`YYYY-MM-DD`, 0000-01-01~9999-12-31). 연산자는 `=`, `>`, `>=`, `<`, `<=`, `between`. **`AND`만 지원**하며 `LIKE`·`IN`·`OR`·`NOT` 부분 표현식은 색인 필터에서 무시되고 가져온 뒤 걸러진다.
- **제한과 비용**: 테이블당 최대 3개. 파티션 n개에 인덱스 m개면 색인 항목 m×n개가 생기고 카탈로그 저장 요금이 붙는다. 인덱스가 있으면 색인 키의 값 형식 검사가 새 파티션에 적용되어 형식이 틀리면 파티션 생성이 실패한다. 이미 쓰는 인덱스의 키 이름·자료형·순서는 못 바꾼다.
- **사용 규칙**: 표현식에 **인덱스의 첫 키가 있어야** 색인이 쓰인다. 예: 인덱스가 (Country, Category, Year)일 때 `Country='US'`는 사용, `Category='Shoes'`만 있으면 모든 파티션을 로드. `OR`가 있으면 사용하지 않고, `IN`은 지원되지 않아 그 부분은 가져온 뒤 걸러진다. 최선 노력 방식이라 못 쓰면 전체 로드로 되돌아간다.
- **엔진 연동**: Redshift Spectrum·EMR·Glue ETL Spark DataFrame은 인덱스가 `ACTIVE`가 되면 쓴다. Athena는 테이블 속성 `partition_filtering.enabled = true`를 따로 켜야 한다(`ALTER TABLE ... SET TBLPROPERTIES`).
- **상태**: `CREATING → ACTIVE → DELETING` 또는 `CREATING → FAILED`. 실패 원인에 암호화된 파티션, 형식이 맞지 않는 값, 값 누락 등이 있다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["GetPartitions<br/>Country='US' AND Category='Shoes'"] --> I{"인덱스 첫 키 포함?"}
  I -->|"예"| S["일부 파티션만 조회"]
  I -->|"아니오·OR 포함"| A["전체 파티션 로드 후 필터"]
```
```mermaid
flowchart TD
  C["CREATING"] --> AC["ACTIVE"] --> D["DELETING"]
  C --> F["FAILED"]
```

## 예시
- 수년치 일별·국가별 파티션 수십만 개 테이블에 `(country, category, year)` 인덱스를 만들고 Athena 테이블 속성을 켜서 질의 준비 시간을 줄임.
- 교육 소재: 인덱스 (A,B,C)에 대해 조건 표현식 8개를 주고 "색인 사용 / 일부 사용 / 미사용"으로 분류하는 퀴즈.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 파티션 인덱스 | 카탈로그 조회를 줄임, 파티션은 계속 등록 필요 |
| [파티션 프로젝션](#partition-projection) | 카탈로그 조회 자체를 계산으로 대체 |
| [MSCK REPAIR TABLE](#msck-repair-table) | 파티션 등록 명령 |
| 파티션 가지치기 | 조건에 맞는 파티션만 읽는 논리 |

## 더 읽을거리
- [AWS Glue: Creating partition indexes](https://docs.aws.amazon.com/glue/latest/dg/partition-indexes.html) — 정의·제한·표현식 예(직접 읽음).
- [AWS Athena: Partition your data](https://docs.aws.amazon.com/athena/latest/ug/partitions.html) — 100만 파티션 스캔 한계(직접 읽음).
