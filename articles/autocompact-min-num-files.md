# autoCompact.minNumFiles

> 자동 압축이 **몇 개 이상의 작은 파일이 쌓였을 때 시작할지** 정하는 Spark 설정(`spark.databricks.delta.autoCompact.minNumFiles`).

## 쉽게 말하면
쓰레기통이 몇 봉지 차면 비울지 정하는 기준과 같다. 너무 낮으면 자주 비우느라 바쁘고, 너무 높으면 쓰레기가 쌓인다.

## 자세히
(Databricks 파일 크기 튜닝 문서 직접 확인.)
- 설정 이름: `spark.databricks.delta.autoCompact.minNumFiles`(Iceberg는 `spark.databricks.iceberg.autoCompact.minNumFiles`). 압축을 시작하는 최소 파일 수.
- 이 문서는 기본값을 명시하지 않는다. 값은 환경 문서를 확인해야 한다.
- 자동 압축은 쓰기가 성공한 뒤 **같은 클러스터에서 동기적으로** 돌고, 이미 압축된 적 없는 파일만 합친다.
- 이력에는 `OPTIMIZE`로 기록되고 `operationParameters.auto`가 `true`다.

## 그림으로 보기
```mermaid
flowchart TD
  W["쓰기 성공"] --> C{"작은 파일 수 >= minNumFiles?"}
  C -->|예| A["자동 압축 실행"]
  C -->|아니오| N["대기"]
```

## 예시
```python
spark.conf.set("spark.databricks.delta.autoCompact.minNumFiles", "50")
```
(값 50은 설명용 예시다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| minNumFiles | 시작 파일 수 기준 |
| [maxFileSize](#autocompact-max-file-size) | 결과 파일 크기 상한 |

## 더 읽을거리
- [Databricks: Tune file size](https://docs.databricks.com/aws/en/delta/tune-file-size) — 직접 읽음.
