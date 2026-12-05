# GX 연 단위 배치의 비합산

> Great Expectations의 **연 단위 배치 정의(`add_batch_definition_yearly`)는 같은 해의 여러 파일을 합치지 않는다.** 정규식에 맞는 파일 중 해당 연도의 *마지막 하나*를 고를 뿐이다. 그래서 "2024년 전체" 검증이 실제로는 12월 파일 하나만 검사하는 착각이 생길 수 있다.

## 쉽게 말하면
"2024년 판매 장부를 검사해 줘"라고 했는데, 검수원이 1월~12월 장부 12권을 합쳐 보는 게 아니라 *가장 마지막 달 장부 한 권*만 꺼내 검사한다. "연 단위"라는 이름에서 기대하는 동작과 다르다.

## 자세히
(출처: great_expectations 1.25.0을 이 세션에서 설치해 직접 실행해 확인, 2026-12-05. 문서 본문은 열어 대조하지 않았다.)
- **실험 설정**: 폴더에 `sales_2024-01.csv`(5행), `sales_2024-02.csv`(7행), `sales_2025-01.csv`(3행)를 두고 `add_batch_definition_yearly("y", regex=r"sales_(?P<year>\d{4})-\d{2}\.csv")`를 만들었다.
- **결과(확인)**: `get_batch(batch_parameters={"year":"2024"})`의 경로는 `data/sales_2024-02.csv` 하나였다. 행 수 기대값 검증에서 **12(=5+7)는 실패(관측 7)**, **7은 성공**했다. 즉 두 2024년 파일이 합쳐지지 않았다.
- **파라미터 없이**: `year`를 안 주면 가장 최근 파일(`sales_2025-01.csv`)이 골라졌다.
- **왜 중요한가**: 월별로 쪼개진 파일을 "연 단위"로 검증한다고 믿으면 나머지 11개월은 검사되지 않는다. 데이터 품질 검증에서 조용히 사각지대가 생긴다.
- **대안(제안, 이 세션에서 일부만 확인)**: ① 연간 파일을 하나로 합친 뒤 검증 ② 월별로 각각 배치를 만들어 반복 실행 ③ 여러 파일을 합친 DataFrame을 만들어 메모리 asset에 `batch_parameters={"dataframe": df}`로 넘기기. 폴더 전체를 하나의 데이터로 읽는 디렉터리 asset은 이 세션에서 시험하지 않았다.
- **일반 교훈**: 이름만 보고 동작을 가정하지 말고, 검증 대상의 행 수나 경로를 로그로 남기거나 `ExpectTableRowCountToEqual` 같은 기대치로 *내가 생각한 범위가 맞는지* 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  F1["2024-01 (5행)"] --> Y["yearly 배치 year=2024"]
  F2["2024-02 (7행)"] --> Y
  Y --> S["선택: 가장 마지막 하나 (7행)"]
  Y -.->|"합치지 않음"| X["12행 아님"]
```
```mermaid
flowchart TD
  Q["연 단위로 전체를 검증하고 싶다"] --> A["미리 합친 파일/DataFrame 사용"]
  Q --> B["월별 배치를 반복 실행"]
```

## 예시
```python
y = asset.add_batch_definition_yearly("y", regex=r"sales_(?P<year>\d{4})-\d{2}\.csv")
batch = y.get_batch(batch_parameters={"year": "2024"})
print(batch.batch_spec["path"])      # data/sales_2024-02.csv  ← 한 파일만
# 범위 확인용 기대치
suite = gx.ExpectationSuite(name="rows", expectations=[
    gx.expectations.ExpectTableRowCountToEqual(value=12)])
print(batch.validate(suite).success) # False: 관측 7행
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 연 단위 배치(GX) | 해당 연도의 *마지막 파일 하나* 선택 |
| 월 단위 배치 | 해당 월의 파일 선택 |
| 여러 파일 합쳐 검증 | 직접 합친 DataFrame 필요 |
| [파일시스템 데이터 소스](#gx-filesystem-datasource) | 이런 배치를 만드는 연결 방식 |
| [월·연 배치](#gx-monthly-yearly-batch) | 정규식으로 기간을 해석하는 규칙 |

## 더 읽을거리
- 이번 글은 `great_expectations` 1.25.0 직접 실행으로 확인했다. 공식 문서(docs.greatexpectations.io)의 Batch Definition 절과 대조해 버전별 차이를 확인해 보길 권한다.
