# 파티션 키는 STRING

> Athena에서 **파티션 키는 `STRING` 타입으로** 정의해야, 파티션 필터링을 Glue 카탈로그로 내려 보낼 수 있다(푸시다운). 파티션 수가 적지 않은 테이블에서 다른 타입은 성능이 나빠질 수 있다.

## 쉽게 말하면
도서관 색인 카드에는 날짜가 "2026-12-09"라는 글자로 적혀 있다. 질의가 "날짜 숫자"로 물어보면 사서가 카드 전체를 꺼내 하나씩 변환해야 하지만, 글자 그대로 물어보면 색인에서 바로 찾는다.

## 자세히
(AWS Athena 성능 최적화 문서 "Optimize data"를 직접 읽었다.)
- **문서의 권고**: 파티션 키 질의 시 Athena는 파티션 필터링을 Glue 데이터 카탈로그로 내려 보내려면 파티션 키 타입이 `STRING`이어야 한다. 파티션 수가 작지 않으면 다른 타입은 성능을 떨어뜨릴 수 있다.
- **날짜·숫자처럼 보이는 값은**: 파티션 키는 문자열로 두고, 질의에서 필요한 타입으로 형변환(cast)한다.
- **표기 형식 맞추기(일반 원칙)**: 문자열 비교는 사전 순이므로 `2026-12-09`처럼 고정 길이 형식(`YYYY-MM-DD`)을 써야 범위 비교(`dt >= '2026-12-01'`)가 의도대로 동작한다. 월을 `9`와 `12`로 쓰면 `'9' > '12'`가 되어 정렬이 어긋난다.
- **반면 Glue 파티션 인덱스는 문자열·숫자·날짜 타입을 지원**(앞서 읽은 Glue 문서)하므로 두 기능의 요구가 다르다. Athena 푸시다운 요건을 따를 때 STRING을 쓴다.
- **관련 모범 사례**: 모든 파티션 키에 등호 조건을 주면 더 빠르고([모든 파티션 키에 등호 조건](#equality-predicate-on-all-keys)), 파티션 수가 수만 개를 넘으면 [인덱스](#partition-index)나 [프로젝션](#partition-projection)을 고려한다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["질의 WHERE dt='2026-12-09'"] --> T{"파티션 키 타입"}
  T -->|"STRING"| P["Glue로 필터 푸시다운<br/>필요한 파티션만 조회"]
  T -->|"DATE·INT 등"| A["모든 파티션 로드 후 필터<br/>느려질 수 있음"]
```
```mermaid
flowchart TD
  F["YYYY-MM-DD 고정 길이"] --> O["사전순 = 날짜순"]
  G["월 9, 12 가변 길이"] --> X["'9' > '12' 순서 오류"]
```

## 예시
- 파티션 키 `dt`를 `string`으로 만들고 질의에서 `CAST(dt AS date)`로 날짜 연산을 한다.
- 교육 소재: `'2026-9-1'`과 `'2026-12-1'`을 문자열로 정렬했을 때 순서가 틀어지는 것을 직접 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| STRING 파티션 키 | Athena 푸시다운 요건 |
| DATE 파티션 키 | 의미는 자연스럽지만 푸시다운이 안 될 수 있음 |
| [파티션 인덱스](#partition-index) | Glue 쪽 색인, 지원 타입이 더 넓음 |
| [파티션 프로젝션](#partition-projection) | 값을 계산해 카탈로그 조회 생략 |

## 더 읽을거리
- [AWS Athena: Optimize data](https://docs.aws.amazon.com/athena/latest/ug/performance-tuning-data-optimization-techniques.html) — 파티션 키 STRING 권고(직접 읽음).
- [AWS Glue: Creating partition indexes](https://docs.aws.amazon.com/glue/latest/dg/partition-indexes.html) — 인덱스의 지원 자료형(직접 읽음).
