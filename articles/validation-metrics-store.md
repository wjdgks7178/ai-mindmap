# 검증 지표 저장소

> 데이터 검증을 돌릴 때마다 나오는 **결과 필드(결측률·위반율·성공 여부 등)를 날짜와 함께 표에 쌓아 두는** 구조다. 한 번의 통과/실패가 아니라 **시계열 추세**를 보고 경보를 걸 수 있게 한다.

## 쉽게 말하면
건강검진 결과표를 매년 보관하면 "작년보다 혈압이 조금씩 오르고 있다"를 알 수 있다. 올해 검사 결과 한 장만 있으면 정상 범위 안이라 안심하지만, 추세는 볼 수 없다. 검증 결과를 쌓는 표가 건강검진 기록 보관함이다.

## 자세히
(Great Expectations 0.18.22 pandas 백엔드로 글쓴이가 직접 실행한 결과를 바탕으로 한다. 저장소 구조 자체는 글쓴이의 제안이며 GX 공식 기능이 아니다. 이전 노드에서 읽은 결과 필드 정의는 [missing과 unexpected의 차이](#missing-vs-unexpected-fields)를 본다.)
- **무엇을 쌓나(직접 실행)**: `validator.validate()`는 `statistics`(`evaluated_expectations`, `successful_expectations`, `unsuccessful_expectations`, `success_percent`)와 기대별 `results`를 준다. 기대마다 `expectation_type`, `kwargs["column"]`, `success`, `result`(`element_count`, `missing_percent`, `unexpected_percent` 등)를 꺼낼 수 있다. 직접 3개 기대(결측 불허 2개, 집합 소속 1개)를 돌렸을 때 세 행 `('expect_column_values_to_not_be_null', 'a', False, 10, None, 20.0)`, `('expect_column_values_to_be_in_set', 'a', False, 10, 20.0, 25.0)`, `('expect_column_values_to_not_be_null', 'b', False, 10, None, 10.0)`이 나왔다. 앞의 세 번째 값이 `success`, 이어서 `element_count`, `missing_percent`, `unexpected_percent`다.
- **주의(직접 확인)**: `not_be_null` 기대의 결과에는 **`missing_percent` 키가 없었다**(None). 기대 종류마다 필드가 다르므로 저장소 스키마의 해당 열은 **NULL 허용**이어야 하고, 누락을 0으로 채우면 안 된다.
- **스키마 제안(해석)**: `run_date`, `dataset`, `expectation_type`, `column`, `success`, `element_count`, `missing_pct`, `unexpected_pct`, `mostly`, `suite_version`, `data_version`. 같은 행이 날짜별로 쌓이도록 `(run_date, dataset, expectation_type, column)`을 키로 둔다. 직접 SQLite로 3일치 같은 결과를 넣어 `count(*)`가 9(3행×3일)임을 확인했다(개념 확인).
- **쓰임**: ① 추세 그래프와 이동 평균 ② [경보 임계](#data-quality-alert-thresholds) 계산용 과거 분포 ③ 규칙·스키마 변경 이력과의 대조 ④ 감사: "어느 날부터 위반율이 올랐나". 
- **함정**: 규칙(기대 목록)이 바뀌면 시계열이 끊긴다 → `suite_version`을 함께 저장. 같은 지표라도 분모가 다르면 비교할 수 없다 → 어느 분모인지 필드 이름에 반영. 결과 원문(JSON)도 별도로 보관하면 나중에 필드를 추가해 재집계할 수 있다. 개인정보가 들어 있는 **예외 값 목록(`partial_unexpected_list`)**은 저장하지 않거나 마스킹한다.

## 그림으로 보기
```mermaid
flowchart LR
  D["매일 데이터"] --> V["검증 실행"]
  V --> R["결과 JSON"]
  R --> E["필드 추출<br/>success · missing · unexpected"]
  E --> S["지표 저장소(표)"]
  S --> T["추세·경보"]
```
```mermaid
flowchart TD
  K["키: run_date + dataset + expectation + column"] --> C1["missing_pct (NULL 허용)"]
  K --> C2["unexpected_pct"]
  K --> C3["suite_version"]
```

## 예시
```python
rows = []
for r in validator.validate().results:
    c, res = r.expectation_config, r.result
    rows.append((today, c.expectation_type, c.kwargs.get("column"),
                 int(r.success), res.get("element_count"),
                 res.get("missing_percent"), res.get("unexpected_percent")))
con.executemany("insert into vm values (?,?,?,?,?,?,?)", rows)
# 추세: select run_date, unexpected_pct from vm where col='a' and expectation like '%in_set%'
```
- 업무 장면: 매일 밤 고객 테이블 검증 결과를 쌓아 두고, 주간 보고에 "이메일 위반율 14일 추세"를 붙인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 검증 지표 저장소 | 결과 지표를 시계열로 보관 |
| GX Data Docs | 사람이 읽는 검증 보고서 |
| [경보 임계값](#data-quality-alert-thresholds) | 저장소의 데이터를 써서 이탈을 판단 |
| 데이터 카탈로그 | 데이터 자산 설명 관리(지표 시계열과 다름) |

## 더 읽을거리
- [Result format (GX 0.18)](https://docs.greatexpectations.io/docs/0.18/reference/learn/expectations/result_format/) — 저장할 결과 필드의 정의(직접 읽음).
