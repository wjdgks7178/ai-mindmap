# CDC 기본 테이블의 두 배 규칙

> BigQuery에서 **CDC(변경 데이터 캡처) 테이블**을 기본 테이블로 쓰는 구체화 뷰는 `max_staleness`를 **기본 테이블 값의 두 배 이상**으로 잡으라고 문서가 안내한다. 그렇지 않으면 질의가 실패할 수 있다.

## 쉽게 말하면
회사 장부(CDC 테이블)가 "최대 10분 늦을 수 있음"이라고 선언했는데, 그 장부를 요약하는 보고서(구체화 뷰)가 "최대 10분 늦음"이라고 약속하면 안 된다. 장부 자체가 이미 10분 늦을 수 있는데 보고서가 그 위에 또 얹히니, 보고서의 약속은 장부의 약속보다 넉넉해야 한다.

## 자세히
(BigQuery 문서 "Introduction to materialized views"를 직접 읽었다. 문서 표현을 정리한 것이며 세부 조건은 변경될 수 있다.)
- **범위(문서)**: `max_staleness`는 **30분 이상 3일 이하**여야 한다.
- **두 배 규칙(문서)**: 구체화 뷰는 CDC 테이블의 **런타임 병합 작업을 실행하지 못한다.** 그래서 뷰의 `max_staleness`를 **기본 테이블 값의 최소 두 배**로 설정해야 한다. CDC 테이블의 현재 버전이 뷰의 `max_staleness`보다 더 오래되었으면 질의는 **실패**한다.
- **함께 오는 제약(문서)**: CDC 기본 테이블을 참조하는 질의가 같은 질의에서 그 뷰도 참조할 수 없다. 스마트 튜닝은 이런 뷰에서 쓸 수 없다.
- **BigLake 기본 테이블(문서)**: 뷰의 `max_staleness`가 BigLake 테이블의 값보다 **커야** 하고 3일 한도 안이어야 한다.
- **왜 두 배인가**: 문서는 이유를 풀어 쓰지 않는다. 해석: 기본 테이블이 최대 N만큼 늦을 수 있고 뷰가 그 위에서 다시 N만큼 늦을 수 있으니 합쳐 최악 2N까지의 지연을 수용하는 설계로 보인다. **이는 추정이며 문서가 명시한 설명이 아니다.**

## 그림으로 보기
```mermaid
flowchart LR
  S["원천 변경 스트림"] --> B["CDC 기본 테이블<br/>max_staleness = N"]
  B --> V["구체화 뷰<br/>max_staleness ≥ 2N"]
  V --> Q["질의"]
```
```mermaid
flowchart TD
  C{"뷰 max_staleness ≥ 기본 테이블 × 2 ?"} -- 예 --> OK["정상 질의"]
  C -- 아니오 --> F["기본 테이블이 더 낡으면 질의 실패"]
```

## 예시
- 기본 테이블 `max_staleness = 15분`이면 뷰는 `INTERVAL 30 MINUTE` 이상으로 둔다(문서의 최소 30분과도 맞는다).
- 설계 회의 체크: "이 뷰의 신선도 약속은 상류 테이블의 약속보다 느슨한가?"

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [max_staleness](#max-staleness) | 뷰가 얼마나 뒤처져도 되는지 |
| 두 배 규칙 | CDC 기본 테이블 위에서의 추가 조건 |
| [증분 갱신](#incremental-refresh) | 변경분만 반영하는 방식 |
| [구체화 뷰 SQL 제약](#mv-supported-sql-limits) | 쓸 수 있는 문법 제한 |

## 더 읽을거리
- [Introduction to materialized views — BigQuery](https://docs.cloud.google.com/bigquery/docs/materialized-views-intro) — max_staleness와 CDC 조건(직접 읽음)
