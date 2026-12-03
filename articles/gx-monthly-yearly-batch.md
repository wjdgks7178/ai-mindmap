# GX 월·연 배치 정의

> GX 1.x에서 파일이 `data_2019-01.csv`처럼 **날짜별로 나뉘어 있을 때**, 파일 이름에 정규식 이름 그룹(`year`, `month`)을 써서 **월·연 단위 배치 정의**를 만들고 검증할 달을 지정하는 방법이다.

## 쉽게 말하면
도서관 서가가 연도별·월별 상자로 나뉘어 있을 때, "2019년 1월 상자"를 이름표(파일명)의 숫자로 골라내는 규칙을 한 번 적어 두면 어느 달이든 같은 규칙으로 꺼낼 수 있다.

## 자세히
(GX Core 문서의 "파일 데이터 연결" 페이지를 직접 읽었다. 1.x 코드 동작은 이번에 직접 실행하지 못했고 문서의 예를 요약했다. 1.0 변화는 [GX Validator 옛 스타일](#gx-validator-legacy)을 본다.)
- **경로 배치 정의(문서)**: `add_batch_definition_path(name=..., path=...)`는 데이터 소스의 `base_directory` 기준 **특정 파일 하나의 모든 레코드를 한 배치로** 돌려준다. 파일이 하나면 이것으로 충분하다.
- **분할(파티션) 배치 정의(문서)**: 파일 이름을 **이름 그룹이 있는 정규식**으로 맞춰 연·월·일 단위로 나눈다. 정규식은 파일 이름에 대해 쓰이고 파일 시스템 데이터 소스에서는 `base_directory` 기준 상대 경로다.
  - **연(yearly)**: `add_batch_definition_yearly`, `year` 그룹. 예: `yellow_tripdata_sample_(?P<year>\d{4})\.csv`
  - **월(monthly)**: `add_batch_definition_monthly`, `year`·`month` 그룹. 예: `yellow_tripdata_sample_(?P<year>\d{4})-(?P<month>\d{2})\.csv`
  - **일(daily)**: `add_batch_definition_daily`, `year`·`month`·`day` 그룹.
- **배치 가져오기(문서)**: `batch_definition.get_batch(batch_parameters={"year": 2019, "month": 1})`로 2019년 1월 파일을 가져온다. 연은 `{"year": 2019}`, 일은 `{"year": 2019, "month": 1, "day": 1}`. 확인은 `print(batch.head())`. **매개변수를 생략하면 가장 최근 날짜**가 기본이다([최신 배치 기본값](#gx-latest-batch-default)).
- **함정(해석)**: ① 정규식의 이름 그룹(`year`·`month`·`day`)은 **지정된 이름 그대로** 써야 문서의 방식에 맞는다 ② `\d{2}`로 두 자리 월을 요구하므로 `2019-1`처럼 한 자리 월 파일은 안 맞는다 ③ 파일명 규칙이 일정하지 않으면(예: 접두사가 달라짐) 일부 파일이 빠질 수 있다 ④ 월 배치 한 개를 검증하는 것이므로 **기간 전체**를 보려면 여러 번 호출하거나 별도 집계가 필요하다.
- **운영 팁(해석)**: 일일·월간 배치 적재 파일을 **날짜가 든 일정한 이름**으로 저장하도록 파이프라인 규약을 정하면 검증 설정이 단순해진다.

## 그림으로 보기
```mermaid
flowchart LR
  F["파일들<br/>data_2019-01.csv · data_2019-02.csv"] --> R["정규식 (?P<year>) (?P<month>)"]
  R --> B["월 배치 정의"]
  B --> G["get_batch(year=2019, month=1)"]
  G --> V["그 달 파일만 검증"]
```
```mermaid
flowchart TD
  D["배치 정의 종류"] --> P["path: 파일 하나"]
  D --> Y["yearly: year"]
  D --> M["monthly: year+month"]
  D --> Dd["daily: year+month+day"]
```

## 예시
```python
batch_definition = file_data_asset.add_batch_definition_monthly(
    name="monthly_trips",
    regex=r"yellow_tripdata_sample_(?P<year>\d{4})-(?P<month>\d{2})\.csv",
)
batch = batch_definition.get_batch(batch_parameters={"year": 2019, "month": 1})
print(batch.head())
```
- 업무 장면: 월 말에 매출 CSV가 월별 파일로 쌓일 때, 이번 달 파일만 골라 데이터 품질을 검증한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| path 배치 정의 | 파일 하나 |
| 월·연 배치 정의 | 파일명 규칙으로 기간별 선택 |
| [최신 배치 기본값](#gx-latest-batch-default) | 매개변수를 생략하면 가장 최근 날짜 |
| 옛 `batching_regex` | 1.0에서 BatchDefinition으로 대체됨(블로그) |

## 더 읽을거리
- [Connect to filesystem data (GX Core)](https://docs.greatexpectations.io/docs/core/connect_to_data/filesystem_data/) — 경로·연·월·일 배치 정의(직접 읽음).
- [Changes to know for GX Core 1.0 (GX 블로그)](https://greatexpectations.io/blog/changes-to-know-for-gx-core-1-0/) — `batch_request`·`batching_regex`가 BatchDefinition으로(앞 노드에서 직접 읽음).
