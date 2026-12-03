# $PARAMETER 표기

> Great Expectations 규칙(Expectation)의 값 자리에 숫자를 직접 쓰지 않고 `{"$PARAMETER": "이름"}`이라는 **딕셔너리 표기로 변수를 넣는** 문법이다. 실행 때 그 이름에 해당하는 값이 들어가 같은 규칙을 값만 바꿔 재사용할 수 있다.

## 쉽게 말하면
시험 채점표에 "합격선: ○○점"이라고 적어 두고 실제 점수는 시험 날 발표하는 것이다. 채점표(규칙)는 그대로이고 합격선(파라미터)만 바뀐다. 매번 채점표를 새로 쓰지 않아도 된다.

## 자세히
(GX 0.18.22 pandas 백엔드에서 글쓴이가 직접 실행해 확인했다. GX 1.x에서는 이름이 `suite_parameters`·`expectation_parameters` 등으로 바뀌었다는 점은 이 노드의 다른 형제 노드에서 다룬다.)
- **문법(직접 실행)**: 값 자리에 `{"$PARAMETER": "min_allowed"}` 같은 딕셔너리를 넣는다. 값은 `v.set_evaluation_parameter("min_allowed", 2)`로 미리 설정했다. 숫자 열 `[1, 5, 9, 12]`에 `min_value`·`max_value`를 각각 `min_allowed`(2), `max_allowed`(10)로 걸자 **`success: False`**, 위반 2건이고 `partial_unexpected_list`는 **`[1, 12]`**였다. 기대 설정(`expectation_config.kwargs`)에는 값이 아니라 **`{'$PARAMETER': 'min_allowed'}` 표기가 그대로** 남아 있었다. 즉 규칙 정의는 변수로 저장되고 평가 시점에 값이 치환된다.
- **식도 가능(직접 실행)**: `max_value={"$PARAMETER": "base * 3"}`(`base`=4)로 걸자 상한 12가 되어 `[1, 5, 9, 12]`가 모두 통과(`success: True`). 문자열 안의 산술 식이 평가된다.
- **없는 이름이면 오류(직접 실행)**: 설정하지 않은 `nope`를 쓰자 **`EvaluationParameterError: No value found for $PARAMETER nope`**가 났다. 조용히 무시되지 않는다.
- **무엇에 쓰나(해석)**: ① **환경별 임계값**(개발·운영에서 다른 허용 범위)을 규칙을 복제하지 않고 주입 ② **이전 검증 결과 값 참조**(예: 어제 행 수의 ±10%)처럼 규칙 값을 동적으로 계산 ③ 같은 스위트를 여러 데이터셋에 재사용. 이 용도 중 어디까지가 0.18에서 공식 지원되는지는 이번 실험으로는 ①의 값 치환과 식 평가까지만 확인했다.
- **주의**: 파라미터 이름 오타는 실행 오류로 드러나지만, **값 자체가 잘못 설정되면**(예: 상한이 너무 큼) 규칙은 조용히 통과한다. 파라미터 값의 출처와 변경 이력을 [문서화](#expectation-suite-design)한다. 또 `$` 표기는 설정 변수의 `${변수}` 치환([GX config_variables](#gx-config-variables))과는 **다른 메커니즘**이다.

## 그림으로 보기
```mermaid
flowchart LR
  R["규칙: between(min=$PARAMETER:min_allowed,<br/>max=$PARAMETER:max_allowed)"] --> E["실행"]
  P["파라미터 사전<br/>min_allowed=2, max_allowed=10"] --> E
  E --> X["값이 치환되어 평가"]
```
```mermaid
flowchart TD
  N["파라미터 이름 조회"] --> F{"값이 설정돼 있나?"}
  F -->|"예"| OK["평가 진행"]
  F -->|"아니오"| ER["EvaluationParameterError"]
```

## 예시
```python
v.set_evaluation_parameter("min_allowed", 2)
v.set_evaluation_parameter("max_allowed", 10)
r = v.expect_column_values_to_be_between(
    "n",
    min_value={"$PARAMETER": "min_allowed"},
    max_value={"$PARAMETER": "max_allowed"},
)
# r.success False, 위반 값 [1, 12]
```
- 업무 장면: 월별 판매량 검증의 허용 범위를 코드 수정 없이 월마다 바꿔 주입한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `$PARAMETER` | 규칙 값 자리를 실행 때 채우는 변수 |
| `${변수}` | 설정 파일의 비밀·접속 문자열 치환 |
| 하드코딩 값 | 규칙마다 값을 직접 씀(재사용 어려움) |
| [이름 변경](#expectation-parameters-naming) | 새 버전에서 파라미터 용어가 달라짐 |

## 더 읽을거리
- [Result format (GX 0.18)](https://docs.greatexpectations.io/docs/0.18/reference/learn/expectations/result_format/) — 결과 필드 해석(앞 노드에서 직접 읽음).
- 이 노드의 동작은 GX 0.18.22를 직접 실행해 확인한 것이며 공식 문서 페이지를 따로 읽지 않았다.
