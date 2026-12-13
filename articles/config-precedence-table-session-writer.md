# 설정 우선순위(테이블·세션·옵션)

> Delta의 Optimized Write는 **테이블 속성 < SQL 세션 설정 < DataFrameWriter 옵션** 순으로 우선한다(Delta OSS 3.1.0+ 문서). 같은 기능을 여러 층에서 켜고 끌 수 있으므로 어느 층이 이기는지 알아야 한다.

## 쉽게 말하면
회사 규정(테이블 속성), 팀장 지시(세션 설정), 오늘 현장 담당자의 즉석 요청(쓰기 옵션)이 충돌하면 보통 가장 구체적이고 가까운 지시가 이긴다. 설정도 같다. 다만 이 비유는 이해를 돕는 것일 뿐, 실제 순서는 문서 표기를 따른다.

## 자세히
(Delta Lake 공식 문서 "Optimizations"와 Databricks "Tune file size" 문서를 직접 읽었다.)
- **Delta OSS 문서**: 켜는 세 방법을 "낮은 우선순위 → 높은 우선순위"로 나열한다. 모두 기본은 미설정(unset).
  1. 테이블 속성 `delta.autoOptimize.optimizeWrite`
  2. SQL 설정 `spark.databricks.delta.optimizeWrite.enabled`
  3. DataFrameWriter 옵션 `optimizeWrite`
- **Databricks 문서**: 같은 두 방식(테이블 속성 `autoOptimize.optimizeWrite`, 세션 설정)을 소개하고, 명시된 유일한 우선순위 규칙은 "**세션 수준 `false`가 워크로드에서 수정되는 모든 테이블에 대해 최적화 쓰기를 끌 수 있다**"는 것이다. 즉 Databricks 문서만으로는 3단 순서를 확인할 수 없다.
- **같은 방식의 Auto compaction**: 테이블 속성 `delta.autoOptimize.autoCompact`와 세션 설정 `spark.databricks.delta.autoCompact.enabled`가 있고, 세션 수준 `false`가 워크로드의 모든 Delta 테이블에 적용될 수 있다는 점이 같다(문서). 단 MERGE·UPDATE·DELETE에서는 Databricks 문서상 항상 켜져 있어 끌 수 없다.
- **실무 팁(일반 원칙)**: 팀에서 기본을 테이블 속성으로 두고, 예외 작업만 세션·옵션으로 덮는다. 문제가 생기면 "어느 층에서 켜졌나"를 `SHOW TBLPROPERTIES`, `SET` 출력, 코드의 writer 옵션 세 곳에서 순서대로 확인한다.
- **한계**: 배포판(Databricks·Fabric·Synapse·Glue)마다 설정 키와 순서가 다를 수 있다. 이 글의 순서는 Delta OSS 3.1.0+ 문서 기준이다.

## 그림으로 보기
```mermaid
flowchart LR
  T["테이블 속성<br/>가장 낮음"] --> S["SQL 세션 설정"]
  S --> W["Writer 옵션<br/>가장 높음"]
```
```mermaid
flowchart TD
  Q["작업이 느리다/파일이 안 합쳐진다"] --> A["테이블 속성 확인"]
  A --> B["세션 SET 확인"]
  B --> C["코드의 writer 옵션 확인"]
```

## 예시
- 테이블에는 `optimizeWrite = true`를 걸어 두고, 한 번만 빠르게 적재해야 하는 배치 작업은 writer 옵션으로 `false`를 지정해 덮는다(Delta OSS 문서의 순서에 따른 설계 예).
- 교육 소재: 세 층에 서로 다른 값을 넣고 어느 값이 적용되는지 `DESCRIBE HISTORY`와 파일 수로 확인하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 테이블 속성 | 테이블에 영구 저장, 모든 작업에 기본 적용 |
| 세션 설정 | 그 세션(클러스터) 동안만 |
| Writer 옵션 | 그 쓰기 한 번에만 |
| [Optimized Write](#optimized-write) | 설정 대상 기능 |
| [Auto compaction](#auto-compaction) | 같은 구조의 형제 기능 |

## 더 읽을거리
- [Delta Lake Optimizations — docs.delta.io](https://docs.delta.io/optimizations-oss/) — 3단 우선순위(직접 읽음)
- [Tune file size — Databricks](https://docs.databricks.com/aws/en/delta/tune-file-size) — 세션 false 규칙(직접 읽음)
