# GX checkpoints 컬렉션

> GX Core 1.x에서는 체크포인트를 `context.add_checkpoint(...)` 같은 컨텍스트 메서드가 아니라 **`context.checkpoints`라는 컬렉션 객체**(`add`·`get`·`all`·`delete`·`add_or_update`)로 다룬다.

## 쉽게 말하면
예전엔 도서관 사서(컨텍스트)에게 "이 책 등록해 줘"를 직접 시켰다면, 1.x에서는 *체크포인트 전용 서가*(컬렉션)가 따로 생겨서 그 서가에서 꺼내고 넣고 지우는 식으로 바뀐 것이다. 데이터 소스·검증 정의·스위트도 모두 같은 서가 방식이다.

## 자세히
(출처: GX Core 공식 문서 "Create a Checkpoint with Actions"를 열어 확인, 그리고 이 세션에서 great_expectations 1.25.0을 설치해 직접 실행해 확인. 2026-12-05.)
- **컬렉션 메서드(실행 확인)**: `context.checkpoints` 객체는 `add`, `add_or_update`, `all`, `delete`, `get`을 제공한다. `hasattr(context, "add_checkpoint")`는 **False**였다(1.25.0).
- **만들기(공식 문서)**: ① `context.validation_definitions.get("이름")`으로 검증 정의를 가져와 목록으로 만든다 ② Action 목록을 정한다(`SlackNotificationAction`, `UpdateDataDocsAction`, `notify_on`은 all·success·failure·critical·warning·info) ③ 선택으로 `result_format`(기본 `SUMMARY`, 예제는 `COMPLETE`) ④ `gx.Checkpoint(name=..., validation_definitions=..., actions=..., result_format=...)` ⑤ `context.checkpoints.add(checkpoint)`로 저장, `context.checkpoints.get(name)`으로 다시 꺼낸다. File Data Context면 Python 세션을 넘어 유지된다.
- **실행(직접 확인)**: `context.checkpoints.get("cp").run(batch_parameters={"dataframe": df})`가 결과 객체를 돌려주고 `.success`로 통과 여부를 본다. 널이 있는 데이터프레임에서 `False`가 나왔다. 정리는 `context.checkpoints.delete("cp")` 후 `all()`이 0건.
- **구버전과의 차이**: 0.x의 `context.add_checkpoint()`·`validations` 목록 방식 대신 `Checkpoint` 객체와 `validation_definitions`를 쓴다([API 버전 차이](#gx-api-version-differences) 참고).
- **주의(제안)**: 이름이 같은 항목을 `add`하면 오류가 날 수 있으므로 갱신이 목적이면 `add_or_update`를 쓴다(이 세션에서는 확인하지 않음).

## 그림으로 보기
```mermaid
flowchart LR
  VD["context.validation_definitions.get"] --> CP["gx.Checkpoint(...)"]
  AC["Action 목록"] --> CP
  CP --> ADD["context.checkpoints.add"]
  ADD --> GET["context.checkpoints.get(name).run(...)"]
  GET --> RES["결과 .success"]
```
```mermaid
flowchart TD
  C["context"] --> DS["data_sources"]
  C --> SU["suites"]
  C --> VD["validation_definitions"]
  C --> CK["checkpoints"]
```

## 예시
```python
import great_expectations as gx, pandas as pd
ctx = gx.get_context()
ds = ctx.data_sources.add_pandas("pd")
bd = ds.add_dataframe_asset("a").add_batch_definition_whole_dataframe("b")
suite = ctx.suites.add(gx.ExpectationSuite(name="s",
        expectations=[gx.expectations.ExpectColumnValuesToNotBeNull(column="x")]))
vd = ctx.validation_definitions.add(gx.ValidationDefinition(name="v", data=bd, suite=suite))
ctx.checkpoints.add(gx.Checkpoint(name="cp", validation_definitions=[vd]))
r = ctx.checkpoints.get("cp").run(batch_parameters={"dataframe": pd.DataFrame({"x": [1, None]})})
print(r.success)   # False
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `context.checkpoints` (1.x) | 컬렉션 객체, `add/get/all/delete` |
| `context.add_checkpoint()` (0.x) | 1.25.0에서는 없음 |
| [Validation Definition](#gx-validation-definition) | 무엇을 어떤 스위트로 검증할지 |
| [Checkpoint와 Action](#gx-checkpoint-actions) | 검증 후 알림 등을 실행하는 단위 |

## 더 읽을거리
- [GX Core — Create a Checkpoint with Actions](https://docs.greatexpectations.io/docs/core/trigger_actions_based_on_results/create_a_checkpoint_with_actions/) — 만들기·저장·재사용 단계(열어 확인).
