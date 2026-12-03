# mostly 파라미터

> Great Expectations의 `mostly`는 데이터 검증에서 **"전체 행 중 이 비율 이상이 조건을 지키면 통과"**라고 허용치를 두는 0~1 사이 값이다. 느슨하게 잡으면 **규칙을 어긴 행이 있어도 검증이 성공**으로 나올 수 있다.

## 쉽게 말하면
시험에서 "100점 만점에 70점이면 합격"이라고 하면 30점어치 틀려도 합격이다. `mostly=0.7`이 그 합격선이다. 합격선을 낮출수록 합격이 쉬워지지만, 틀린 문제가 있다는 사실은 성적표에 그대로 남는다.

## 자세히
(Great Expectations 0.18 문서의 "Standard arguments for Expectations" 페이지를 직접 읽었다. 최신 버전은 다를 수 있으니 사용 중인 버전의 문서를 확인해야 한다.)
- **정의(문서)**: "`mostly`는 모든 `column_map_expectations`에서 자동으로 쓸 수 있는 특수 인수"이며 **0과 1 사이의 실수**여야 한다. 퍼센트로 취급해 "**`mostly` 비율만큼의 행이 `True`로 평가되는 한**" 기대(Expectation)가 성공한다. 열 단위 맵 기대와 다열 맵 기대에서 쓸 수 있다.
- **문서의 예**: 값 0~9인 열에 "값이 0~7 사이"라는 기대를 걸면 `mostly` 없이는 `"success": False`, `mostly=0.7`이면 `"success": True`다. 통과해도 결과 블록은 **예외를 계속 보고**한다: `unexpected_percent: 0.2`, `unexpected_count: 2`, `partial_unexpected_list: [8, 9]`, `unexpected_percent_nonmissing: 0.2`. 문서는 "`mostly`가 있는 기대는 **성공해도 예외 목록을 돌려준다**"고 쓴다.
- **기본값(검색 요약, 2차 확인)**: 코드에 `mostly`의 기본값이 1.0(모든 행이 통과해야 함)으로 정의돼 있다는 서술이 있으나, 이번에 읽은 문서 페이지에는 기본값이 명시되지 않았다. 직접 확인이 필요하다.
- **함정(해석)**: ① **느슨한 `mostly`는 위반을 성공으로 바꾼다.** 필수 열(`not null`)에 `mostly=0.9`를 걸면 10%가 비어도 통과다. 그래서 필수 규칙에는 1.0을 쓰고, 어쩔 수 없는 오염에만 허용치를 둔다. ② **통과해도 `unexpected_percent`를 감시하지 않으면** 위반 비율이 서서히 늘어도 모른다. ③ 허용치는 **데이터 크기에 따라** 의미가 다르다(100만 행에서 5%는 5만 행). ④ 결측 처리는 이 페이지에 설명이 없어 글쓴이가 pandas 백엔드(GX 0.18.22)로 직접 실험했다. 10행 중 2행이 결측, 6행이 허용 집합에 속하고 2행이 집합 밖일 때 `expect_column_values_to_be_in_set`에서 `mostly=0.75`는 **성공**, `0.8`은 **실패**였다. 즉 판정 분모가 **결측을 뺀 8행**이다(6/8=0.75). 자세한 차이는 [missing과 unexpected의 차이](#missing-vs-unexpected-fields).
- **좋은 쓰임**: 실제 데이터가 완벽하지 않은 현실에서 "**이 정도까지는 정상 잡음**"이라는 합의를 코드로 남기고, 그 선을 넘으면 경보하게 하는 것이다. 허용치와 근거(왜 0.95인가)를 문서화한다.

## 그림으로 보기
```mermaid
flowchart LR
  D["행 10개: 값 0~9"] --> E["기대: 0~7 사이"]
  E --> R{"mostly"}
  R -->|"없음(1.0)"| F["success: False"]
  R -->|"0.7"| T["success: True<br/>unexpected_percent 0.2 보고"]
```
```mermaid
flowchart TD
  M["mostly 설정"] --> L["느슨함"]
  M --> S["엄격함(1.0)"]
  L --> L1["위반이 있어도 성공"]
  L --> L2["unexpected_percent를 따로 감시"]
  S --> S1["필수 규칙에 적합"]
```

## 예시
```python
import great_expectations as gx
# 0.18 계열 개념 코드
validator.expect_column_values_to_be_between("score", min_value=0, max_value=7, mostly=0.7)
# success: True 이지만 result.unexpected_percent = 0.2 를 경보 지표로 저장
```
- 업무 장면: 고객 데이터의 이메일 형식 검증에 `mostly=0.98`을 두되, 통과하더라도 `unexpected_percent`가 주간 단위로 오르면 알림을 보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| mostly | 행 단위 통과 비율의 허용치 |
| `unexpected_percent` | 실제 위반 비율(통과해도 보고됨) |
| [필수 열 규칙](#required-column-rules) | `not null`처럼 엄격해야 하는 규칙 |
| [품질 경보 임계값](#data-quality-alert-thresholds) | 위반 비율이 오를 때 경보하는 기준 |

## 더 읽을거리
- [Standard arguments for Expectations (GX 0.18)](https://docs.greatexpectations.io/docs/0.18/reference/learn/expectations/standard_arguments/) — `mostly`의 정의·예·결과 블록(직접 읽음).
