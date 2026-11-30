# unexpected_index_list

> Great Expectations 검증 결과에서 **조건을 어긴 행의 인덱스 전체 목록**이다. `result_format`이 **COMPLETE**일 때만 나오고(0.18 문서 기준), 어떤 컬럼을 인덱스로 쓸지는 `unexpected_index_column_names`로 정한다. 위반 값 최대 20개를 보여 주는 `partial_unexpected_*`와 달리 **전부** 준다.

## 쉽게 말하면
시험에서 틀린 문제 번호가 SUMMARY에는 "대표 20개"만 나오고, COMPLETE에서야 "틀린 문제 번호 전체 목록"이 나온다. 목록이 있어야 틀린 행을 찾아 고치거나 격리할 수 있다.

## 자세히
GX 0.18 문서 `result_format` 페이지를 직접 읽었다(버전에 따라 다를 수 있으니 사용 중인 버전의 문서·결과 객체를 확인한다).
- **필드와 단계별 제공 여부**
  | 필드 | BASIC | SUMMARY | COMPLETE |
  |---|---|---|---|
  | `unexpected_index_list` | 아니오 | 아니오 | **예** |
  | `unexpected_index_query` | 아니오 | 아니오 | **예** |
  | `unexpected_list` | 아니오 | 아니오 | **예** |
  | `partial_unexpected_index_list` | 아니오 | **예** | 예 |
- **정의(문서)**
  - `unexpected_index_list`: `unexpected_index_column_names`가 정의한 대로 표시된 예상 밖 값들의 **인덱스**.
  - `unexpected_index_query`: SQL·Spark에서는 **모든 예상 밖 값을 조회하는 쿼리**, Pandas에서는 전체 예상 밖 인덱스 목록.
  - `unexpected_list`: 기대를 어긴 모든 값. 문서는 이 값이 Data Docs에는 표시되지 않는다고 적는다.
  - `partial_unexpected_index_list`: 최대 20개 인덱스(SUMMARY 이상).
- **사전(dict) 전용 키**
  - `unexpected_index_column_names`: 인덱스로 쓸 컬럼(예: 기본키 `pk_column`).
  - `return_unexpected_index_query`: 기본값 True. False면 쿼리 출력 억제.
  - `include_unexpected_rows`: 예상 밖 값이 있는 **행 전체**를 반환. `BOOLEAN_ONLY`보다 자세한 명시적 `result_format`이 필요하고, 큰 테이블에서는 통제가 안 될 수 있다고 경고한다.
- **설정 예(문서)**
  ```python
  validator.expect_column_values_to_be_in_set(
      column="my_var", value_set=["A", "B"],
      result_format={
          "result_format": "COMPLETE",
          "unexpected_index_column_names": ["pk_column"],
          "return_unexpected_index_query": True,
      },
  )
  ```
- **실무(제안)**: 대규모 테이블에서는 COMPLETE가 결과 객체를 키우므로 기본은 SUMMARY로 두고, 위반이 발견된 뒤에만 COMPLETE로 재검증한다. 기본키 컬럼을 인덱스로 지정해야 행을 정확히 가리킬 수 있다. 위반 행을 별도 테이블에 격리하는 파이프라인에서는 `unexpected_index_query`로 SQL/Spark에서 바로 조회한다.

## 그림으로 보기
```mermaid
flowchart LR
  B["BASIC: 개수·비율"] --> S["SUMMARY: + 대표 20개 값·인덱스"]
  S --> C["COMPLETE: + 전체 인덱스·값·쿼리"]
```
```mermaid
flowchart TD
  V["검증 실패"] --> F{"원인 분석 필요?"}
  F -->|"예"| C2["COMPLETE + unexpected_index_column_names"]
  C2 --> Q["위반 행 조회·격리"]
  F -->|"아니오"| S2["SUMMARY 유지(가볍게)"]
```

## 예시
```python
res = validator.expect_column_values_to_be_in_set(
    "grade", ["A", "B"],
    result_format={"result_format": "COMPLETE",
                   "unexpected_index_column_names": ["order_id"]})
bad_ids = [row for row in res.result["unexpected_index_list"]]
```
- 교육 활용: 100행 테이블에 위반 25행을 넣고 SUMMARY와 COMPLETE의 결과 크기·내용 차이를 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `partial_unexpected_index_list` | 최대 20개 인덱스(SUMMARY 이상) |
| `unexpected_index_list` | 전체 인덱스(COMPLETE) |
| `unexpected_list` | 위반한 값 자체의 목록(COMPLETE) |
| `include_unexpected_rows` | 위반 행 전체를 결과에 포함 |
| [GX result_format](#gx-result-format) | 단계 전체 개요 |

## 더 읽을거리
- [Result format (GX 0.18)](https://docs.greatexpectations.io/docs/0.18/reference/learn/expectations/result_format/) — 필드 표와 사전 키(직접 읽음).
