# expectation_parameters 이름 변경

> Great Expectations의 **런타임 파라미터**는 버전에 따라 부르는 이름이 달라졌다. 0.18에서는 `evaluation_parameters`(`set_evaluation_parameter`)로, 최신 GX Core 문서에서는 **`expectation_parameters`**(체크포인트 `run()`의 인수)로 설명된다. 값 자리에 넣는 `$PARAMETER` 표기는 같다.

## 쉽게 말하면
같은 도구가 새 판에서 메뉴 이름만 바뀐 경우와 같다. "합격선을 나중에 넣는 칸"은 그대로인데 설명서 제목이 "평가 변수"에서 "기대 변수"로 바뀌었다. 옛 설명서를 보고 새 판에서 같은 이름을 찾으면 헤맨다.

## 자세히
(GX 0.18.22를 글쓴이가 직접 실행해 확인한 이름과, 최신 GX Core 문서 한 페이지(버전 선택기에 1.25.0·0.18.21·0.17.x가 보임)를 직접 읽어 비교했다. 문서 페이지에는 이름이 바뀐 이력이 쓰여 있지 않아 **"이름이 달라 보인다"는 관찰**이며 공식 변경 설명이 아니다.)
- **0.18 쪽(직접 실행)**: `v.set_evaluation_parameter("min_allowed", 2)`로 값을 설정하고 규칙에는 `{"$PARAMETER": "min_allowed"}`를 쓴다. 없는 이름이면 `EvaluationParameterError`. 결과에서도 `evaluation_parameters` 키가 최상위에 나왔다([GX 검증 결과 JSON](#gx-validation-result-json)).
- **최신 문서 쪽(직접 읽음)**: 문서는 "런타임 파라미터는 **`expectation_parameters` 인수에 딕셔너리를 넘겨** 제공한다"고 하며, 이 인수는 **체크포인트의 `run()` 메서드**에 있다고 설명한다. 규칙을 만들 때 "키가 `$PARAMETER`인 딕셔너리를 넘기고, 그 값은 런타임 딕셔너리에서 찾을 이름"이라고 한다. 예:
  ```python
  gx.expectations.ExpectColumnMaxToBeBetween(
      column="passenger_count",
      min_value={"$PARAMETER": "expect_passenger_max_to_be_above"},
      max_value={"$PARAMETER": "expect_passenger_max_to_be_below"},
  )
  runtime_expectation_parameters = {"expect_passenger_max_to_be_above": 4, "expect_passenger_max_to_be_below": 6}
  ```
- **무엇이 런타임에 묶일 수 있나(문서)**: 열·테이블·데이터 소스·심각도(severity)에 관한 파라미터는 **규칙을 만들 때 정해야** 하고, 다른 파라미터는 생성 때 값을 주거나 런타임 조회 이름을 줄 수 있다.
- **이 페이지에 없는 것(문서 확인)**: `suite_parameters`·`batch_parameters`·`validate` 메서드는 언급되지 않는다. 이름 변경의 공식 설명도 없다. 이 노드의 제목에 있는 "이름 변경"은 **0.18의 `evaluation_parameters`와 최신 문서의 `expectation_parameters`를 비교한 관찰**이며, 중간 버전(1.x 초기)의 `suite_parameters` 등 용어는 읽은 자료로 확인하지 못했다.
- **이관할 때 점검(해석)**: ① 0.18 코드의 `set_evaluation_parameter`는 최신에서 **체크포인트 `run(expectation_parameters=...)`**로 옮겨야 하는지 ② 같은 `$PARAMETER` 표기는 유지되는지 ③ 사용 중인 정확한 버전의 문서 사본을 기준으로 삼는다. 파라미터 이름이 문자열이라 **오타는 런타임 오류**로 드러난다.

## 그림으로 보기
```mermaid
flowchart LR
  A["0.18: set_evaluation_parameter"] --> M["$PARAMETER 표기(동일)"]
  B["최신 문서: expectation_parameters<br/>체크포인트 run() 인수"] --> M
  M --> R["규칙 값이 실행 때 치환"]
```
```mermaid
flowchart TD
  P["파라미터 종류"] --> C["열·테이블·데이터 소스·심각도"]
  P --> O["그 밖의 규칙 값"]
  C --> C1["규칙 생성 때 고정"]
  O --> O1["생성 때 값 또는 런타임 조회 이름"]
```

## 예시
```python
# 최신 문서 방식(개념): 체크포인트 실행 때 값 주입
checkpoint.run(expectation_parameters={
    "expect_passenger_max_to_be_above": 4,
    "expect_passenger_max_to_be_below": 6,
})
```
- 업무 장면: 라이브러리를 0.18에서 새 판으로 올릴 때 "파라미터 설정 코드가 어디로 가는지" 목록을 만들어 하나씩 옮기고 테스트한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| evaluation_parameters(0.18) | 옛 이름. 검증기에 값 설정 |
| expectation_parameters(최신 문서) | 체크포인트 run()에 딕셔너리로 전달 |
| [$PARAMETER 표기](#dollar-parameter-syntax) | 두 버전에서 모두 값 자리에 넣는 표기 |
| 비밀 치환 `${}` | 설정 파일 치환(다른 메커니즘) |

## 더 읽을거리
- [Create an Expectation (GX Core)](https://docs.greatexpectations.io/docs/core/define_expectations/create_an_expectation/) — `$PARAMETER`와 `expectation_parameters`(직접 읽음, 이름 변경 이력은 없음).
