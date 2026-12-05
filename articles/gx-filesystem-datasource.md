# GX 파일시스템 데이터 소스

> Great Expectations에서 **폴더에 있는 CSV 같은 파일을 데이터로 연결하는 방식**이다. 폴더를 데이터 소스(`add_pandas_filesystem`)로 등록하고, 파일 묶음을 asset(`add_csv_asset`)으로 정의한 뒤, 배치 정의로 *어느 파일을 검증할지* 고른다.

## 쉽게 말하면
서류 보관함(폴더)에 월별 판매 파일이 쌓여 있다고 하자. 먼저 "이 보관함을 쓰겠다"(데이터 소스)고 등록하고, "이 보관함의 `sales_*.csv`는 판매 자료다"(asset)라고 이름을 붙이고, 검사할 때마다 "이번 달 파일"처럼 한 장을 꺼낸다(배치).

## 자세히
(출처: great_expectations 1.25.0을 이 세션에서 설치해 파일 3개로 직접 실행해 확인, 2026-12-05. 정확한 인자는 버전별로 달라질 수 있어 공식 문서 확인.)
- **계층**: `context.data_sources.add_pandas_filesystem("fs", base_directory="data")` → `ds.add_csv_asset("sales")`(실행 결과 `CSVAsset`) → asset의 배치 정의.
- **배치 정의 종류(확인)**: 
  - `add_batch_definition_path(이름, "sales_2024-01.csv")`: 파일 하나를 직접 지정. 결과 batch_spec은 `path: data/sales_2024-01.csv`, `reader_method: read_csv`.
  - `add_batch_definition_monthly(이름, regex=...)`·`add_batch_definition_yearly(...)`: 파일명 정규식의 이름 붙은 그룹(`year`, `month`)으로 기간을 해석한다.
- **파라미터 없이 가져오기**: 월 단위 배치는 `get_batch()`만 하면 **가장 최근 파일**(`sales_2025-01.csv`)을 골랐다.
- **파라미터로 고르기**: `get_batch(batch_parameters={"year":"2024","month":"02"})` → `data/sales_2024-02.csv`.
- **체크포인트에서**: 실행할 때 같은 `batch_parameters`를 넘겨 어느 파일을 검증할지 정한다.
- **주의(확인)**: `regex`에는 반드시 이름 붙은 그룹이 있어야 파라미터가 정해진다(이 세션에서 그룹 없는 경우는 시험하지 않음). 연 단위 배치가 여러 파일을 합치지는 않는다([연 단위 비합산](#gx-yearly-no-merge) 참고).

## 그림으로 보기
```mermaid
flowchart LR
  F["폴더 data/"] --> DS["add_pandas_filesystem"]
  DS --> A["add_csv_asset: sales"]
  A --> BD["배치 정의: path·monthly·yearly"]
  BD --> B["get_batch → 파일 1개"]
  B --> V["검증"]
```
```mermaid
flowchart TD
  P["batch_parameters 없음"] --> L["가장 최근 파일"]
  Q["year=2024, month=02"] --> S["sales_2024-02.csv"]
```

## 예시
```python
import great_expectations as gx
ctx = gx.get_context()
ds = ctx.data_sources.add_pandas_filesystem("fs", base_directory="data")
asset = ds.add_csv_asset("sales")
monthly = asset.add_batch_definition_monthly(
    "monthly", regex=r"sales_(?P<year>\d{4})-(?P<month>\d{2})\.csv")
batch = monthly.get_batch(batch_parameters={"year": "2024", "month": "02"})
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 파일시스템 데이터 소스 | 폴더의 파일을 연결 |
| 메모리 데이터프레임 asset | 코드 안 DataFrame을 전달(`batch_parameters={"dataframe": df}`) |
| [Batch Definition](#gx-batch-definition) | 어떤 파일 조각을 쓸지 정의 |
| [월·연 배치](#gx-monthly-yearly-batch) | 파일명 규칙으로 기간 선택 |

## 더 읽을거리
- 이번 글은 공식 문서를 열어 읽지 않고 `great_expectations` 1.25.0을 직접 실행해 확인한 내용이다. 공식 문서(docs.greatexpectations.io)의 Connect to data 절과 대조해 보길 권한다.
