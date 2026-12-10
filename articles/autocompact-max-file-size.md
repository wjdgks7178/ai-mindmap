# autoCompact.maxFileSize

> 자동 압축이 만드는 **결과 파일의 최대 크기**를 정하는 Spark 설정(`spark.databricks.delta.autoCompact.maxFileSize`).

## 쉽게 말하면
상자에 짐을 합칠 때 상자 하나가 너무 커지지 않게 정하는 용량 한도다.

## 자세히
(Databricks 문서 직접 확인.)
- 설정: `spark.databricks.delta.autoCompact.maxFileSize` / Iceberg 대응 설정.
- 문서는 기본값을 적지 않았다.
- 테이블 속성 `delta.autoOptimize.autoCompact` 값: `auto`(권장, 목표 파일 크기를 튜닝), `legacy`(= true), `true`(128MB 목표·동적 크기 조정 없음), `false`(끔).
- 세션 수준 `false`는 그 작업에서 건드리는 모든 테이블의 자동 압축을 끈다.
- 파일 크기 목표는 [targetFileSize](#delta-target-file-size-property)와 [자동 조정](#file-size-autotune)도 영향을 준다.

## 그림으로 보기
```mermaid
flowchart LR
  S["작은 파일들"] --> M["합치기"]
  M --> L{"maxFileSize 이하?"}
  L -->|예| O["결과 파일"]
  L -->|아니오| X["여러 파일로 분할"]
```

## 예시
`auto` 모드를 쓰면 크기를 직접 정하지 않아도 되므로 대부분 이쪽을 권장한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| maxFileSize | 결과 파일 크기 상한 |
| [minNumFiles](#autocompact-min-num-files) | 시작 기준 |

## 더 읽을거리
- [Databricks: Tune file size](https://docs.databricks.com/aws/en/delta/tune-file-size) — 직접 읽음.
