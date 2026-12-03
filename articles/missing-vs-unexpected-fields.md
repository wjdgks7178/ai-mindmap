# missing과 unexpected 필드의 차이

> Great Expectations 검증 결과의 **`missing_*`는 값이 비어 있는 행**, **`unexpected_*`는 기대 조건을 어긴 행**을 센다. 기대(Expectation)의 종류에 따라 **결측이 위반으로 잡히기도, 아예 제외되기도** 해서 같은 열인데 숫자가 다르게 나온다.

## 쉽게 말하면
설문 응답을 채점할 때 "빈칸"과 "틀린 답"은 다르다. 빈칸 20%에 틀린 답 20%라면 전체 대비 틀린 비율 20%, **답을 쓴 사람 중** 틀린 비율은 25%다. 어느 분모로 말하는지에 따라 숫자가 달라진다.

## 자세히
(GX 0.18 "result format" 문서를 직접 읽고, 글쓴이가 pandas 백엔드로 직접 실행해 확인했다. 환경: Python 3.13, `great_expectations==0.18.22`, 10행 데이터 `["A","B",None,"C","A",None,"B","D","A","B"]`.)
- **필드 정의(문서)**: `element_count`(열의 전체 값 수), `missing_count`/`missing_percent`(결측 값 수/비율), `unexpected_count`(예상 밖 값 수), `unexpected_percent`("예상 밖 값의 전체 비율"), `unexpected_percent_nonmissing`("**결측을 분모에서 뺀** 예상 밖 비율"). 문서는 `unexpected_percent_total`을 정의하지 않고 예시 출력에만 나온다. 결측이 다른 비율에서 어떻게 처리되는지도 문서에는 없다.
- **직접 실행 1 — `expect_column_values_to_be_in_set("a", ["A","B"])`**: `element_count` 10, `missing_count` **2**, `missing_percent` 20.0, `unexpected_count` **2**(C, D), `unexpected_percent` **25.0**, `unexpected_percent_total` **20.0**, `unexpected_percent_nonmissing` **25.0**. 즉 이 기대에서 **결측 행은 위반으로 세지 않고 제외**되며 `unexpected_percent`의 분모는 결측을 뺀 8행(2/8=25%)이다. `unexpected_percent_total`은 전체 10행 기준(2/10=20%)이다.
- **직접 실행 2 — `expect_column_values_to_not_be_null("a")`**: `unexpected_count` **2**, `unexpected_percent` 20.0, `unexpected_percent_total` 20.0이고 `partial_unexpected_list`는 비어 있다. 여기서는 **결측 자체가 위반**이라 `missing_*` 필드는 결과에 없다. 같은 열에서도 기대 종류마다 보고되는 필드가 달랐다.
- **`mostly`와의 관계(직접 실행)**: 같은 데이터에서 `in_set`에 `mostly=0.74`와 `0.75`는 성공, `0.8`은 실패였다. 통과 비율이 **결측을 뺀 8행 중 6행 = 0.75**이기 때문이다. 그러므로 결측이 많으면 `mostly`가 실제보다 후하게 작동할 수 있다([mostly 파라미터](#mostly-parameter)).
- **감시할 때의 실수(해석)**: ① 결측률과 위반율을 **하나의 지표**로 합치면 원인이 섞인다. 둘을 따로 시계열로 쌓는다([검증 지표 저장소](#validation-metrics-store)). ② `in_set`처럼 결측을 제외하는 기대만 걸어 두면 **결측이 늘어도 통과**한다. 결측은 `not_be_null`로 따로 점검한다. ③ 보고서에서 어느 분모인지(전체 vs 결측 제외) 라벨을 밝힌다. 이 실험은 pandas 백엔드 결과이며 SQL·Spark 백엔드에서 같은지는 확인하지 못했다([SQL 백엔드 NULL 처리](#sql-null-handling-validation)).

## 그림으로 보기
```mermaid
flowchart TD
  R["10행"] --> M["결측 2행"]
  R --> V["값 있는 8행"]
  V --> OK["집합 안 6행"]
  V --> U["집합 밖 2행"]
  U --> P1["unexpected_percent_nonmissing = 2/8 = 25%"]
  R --> P2["unexpected_percent_total = 2/10 = 20%"]
```
```mermaid
flowchart LR
  A["in_set 기대"] --> A1["결측 제외 · missing_* 보고"]
  B["not_be_null 기대"] --> B1["결측이 곧 위반 · unexpected_*"]
```

## 예시
```python
import pandas as pd, great_expectations as gx
df = pd.DataFrame({"a": ["A","B",None,"C","A",None,"B","D","A","B"]})
v = gx.from_pandas(df)                          # GX 0.18 레거시 API
print(v.expect_column_values_to_be_in_set("a", ["A","B"]).result)
# missing_count 2, unexpected_count 2, unexpected_percent 25.0, unexpected_percent_total 20.0
print(v.expect_column_values_to_not_be_null("a").result)
# unexpected_count 2, unexpected_percent 20.0
```
- 업무 장면: 고객 등급 열의 "허용 등급 외 값" 비율은 결측을 뺀 분모로, "비어 있음" 비율은 전체 분모로 따로 대시보드에 올린다.

## 헷갈리는 것과 비교
| 필드 | 분모·의미 |
|---|---|
| missing_percent | 결측 행 / 전체 행 |
| unexpected_percent | 기대에 따라 다름(위 실험에서는 결측 제외 분모) |
| unexpected_percent_total | 전체 행 기준 |
| unexpected_percent_nonmissing | 결측 제외 기준 |

## 더 읽을거리
- [Result format (GX 0.18)](https://docs.greatexpectations.io/docs/0.18/reference/learn/expectations/result_format/) — 결과 필드 정의(직접 읽음).
- [Standard arguments for Expectations (GX 0.18)](https://docs.greatexpectations.io/docs/0.18/reference/learn/expectations/standard_arguments/) — `mostly`와 결과 블록(직접 읽음).
