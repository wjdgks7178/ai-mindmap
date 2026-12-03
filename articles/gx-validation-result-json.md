# GX 검증 결과 JSON

> Great Expectations(GX)가 검증을 끝내면 돌려주는 **결과 객체의 JSON 구조**다. 전체 성공 여부, 통계, 기대별 결과, 실행 메타 정보가 들어 있어 저장·집계·경보의 원재료가 된다.

## 쉽게 말하면
시험 성적표다. 맨 위에 "합격/불합격", 그 아래 "총 몇 문제 중 몇 개 맞았나", 문제별 채점 결과, 맨 아래에 "언제 어떤 시험지로 채점했나"가 적혀 있다. 성적표를 그대로 보관하면 나중에 다른 방식으로 다시 집계할 수 있다.

## 자세히
(GX 0.18.22 pandas 백엔드에서 글쓴이가 `validator.validate().to_json_dict()`를 직접 실행해 확인한 구조다. 더 최신 GX(1.x)는 다를 수 있다. 운영 중인 비밀·개인정보가 든 값은 실제 결과에 포함될 수 있다.)
- **최상위 키(직접 확인)**: `success`, `results`, `evaluation_parameters`, `statistics`, `meta`.
- **`statistics`**: `evaluated_expectations`(평가한 기대 수), `successful_expectations`, `unsuccessful_expectations`, `success_percent`. 직접 실행에서 기대 1개가 실패해 `1 / 0 / 1 / 0.0`이었다.
- **`meta`(직접 확인한 키)**: `great_expectations_version`(실행에서 `0.18.22`), `expectation_suite_name`, `run_id`, `batch_kwargs`, `batch_markers`, `batch_parameters`, `validation_time`, `expectation_suite_meta`. 어떤 버전·스위트·실행·배치로 만든 결과인지 **재현성 정보**가 여기 있다.
- **`results[]`의 각 항목(직접 확인)**: `success`, `expectation_config`(`expectation_type`, `kwargs`: 예 `{'column': 'a', 'result_format': 'BASIC'}`), `result`, `meta`, `exception_info`. 예: 결측 불허 기대의 `result`는 `{'element_count': 4, 'unexpected_count': 1, 'unexpected_percent': 25.0, 'unexpected_percent_total': 25.0, 'partial_unexpected_list': []}`이었다(`not_be_null`이라 `missing_*`는 없음).
- **`result_format`이 필드 양을 정한다**: 기본 `BASIC`에서 위처럼 요약 필드가 나온다. 더 자세한 목록이 필요하면 `COMPLETE` 등을 쓰는 방식이 문서에 있다(필드 정의는 [missing과 unexpected의 차이](#missing-vs-unexpected-fields)).
- **저장 위치**: 체크포인트를 쓰는 프로젝트에서는 결과가 `uncommitted/` 아래 검증 저장소에 쌓이는 것이 기본 구조로 알려져 있다(이번에 직접 확인하지 않았다). 이 폴더는 커밋 대상이 아니다.
- **보관·가공 요령(해석)**: ① 원문 JSON을 날짜별로 **그대로 보관**한다 ② `results[]`에서 `expectation_type`·`column`·`success`와 비율 필드를 뽑아 [지표 저장소](#validation-metrics-store)에 쌓는다 ③ `partial_unexpected_list`에는 **실제 값**이 들어 있어 개인정보일 수 있으니 저장 전 마스킹한다 ④ `meta.great_expectations_version`을 함께 저장해 버전 변화에 따른 필드 차이를 추적한다.

## 그림으로 보기
```mermaid
flowchart TD
  R["검증 결과 JSON"] --> S["success"]
  R --> ST["statistics<br/>평가·성공·실패·성공률"]
  R --> RS["results[]<br/>기대별 결과"]
  R --> M["meta<br/>버전·스위트·run_id·시각"]
  RS --> C["expectation_config"]
  RS --> RE["result<br/>비율·개수·예외 목록"]
```
```mermaid
flowchart LR
  J["결과 JSON(원문 보관)"] --> X["필드 추출"]
  X --> DB["지표 저장소"]
  J --> A["감사·재집계"]
```

## 예시
```python
d = validator.validate().to_json_dict()
print(d["statistics"])                 # {'evaluated_expectations': 1, ...}
for r in d["results"]:
    cfg = r["expectation_config"]
    print(cfg["expectation_type"], cfg["kwargs"].get("column"), r["success"], r["result"])
```
- 업무 장면: 매일 검증 결과 JSON을 날짜별 파일로 보관해 두고, 규칙을 바꾼 뒤 과거 결과를 새 기준으로 재집계한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 검증 결과 JSON | 한 번의 실행 결과 원문 |
| Data Docs | 결과를 사람이 읽기 좋게 만든 HTML |
| [검증 지표 저장소](#validation-metrics-store) | 결과에서 뽑은 지표를 시계열로 쌓음 |
| 기대 스위트(JSON) | 규칙 정의(결과가 아님) |

## 더 읽을거리
- [Result format (GX 0.18)](https://docs.greatexpectations.io/docs/0.18/reference/learn/expectations/result_format/) — 결과 필드 정의(앞 노드에서 직접 읽음).
