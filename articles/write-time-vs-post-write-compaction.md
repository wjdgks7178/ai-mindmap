# 쓰기 시점 vs 쓰기 후 압축

> 작은 파일을 막는 방법은 **쓰기 중에 크기를 맞추는 최적화된 쓰기**와 **쓰기 뒤에 합치는 압축(자동 압축·OPTIMIZE)** 두 갈래다.

## 쉽게 말하면
택배 상자를 처음부터 알맞은 크기로 싸는 방식(쓰기 시점)과, 나중에 모아서 다시 포장하는 방식(쓰기 후)이다.

## 자세히
(Databricks 문서 직접 확인.)
| | 최적화된 쓰기 | 자동 압축 | OPTIMIZE |
|---|---|---|---|
| 시점 | 쓰는 도중(셔플) | 쓰기 직후(동기) | 별도 실행 |
| 속성 | `autoOptimize.optimizeWrite` | `autoOptimize.autoCompact` | 명령 |
- 최적화된 쓰기는 파티션 테이블에서 가장 효과적, 128MB 목표(`true`). `MERGE`, 서브쿼리 있는 `UPDATE`/`DELETE`는 기본 활성, SQL 웨어하우스의 `CTAS`·`INSERT`도 기본 활성.
- 주의: 최적화된 쓰기가 켜져 있을 때 쓰기 직전 `coalesce(n)`·`repartition(n)`을 쓰지 말라고 문서는 말한다.
- 세션 수준 `false`는 테이블 설정보다 앞서 끈다. 그 밖의 우선순위는 문서에 명시돼 있지 않다.

## 그림으로 보기
```mermaid
flowchart LR
  W["쓰기"] --> O["최적화된 쓰기: 셔플로 크기 맞춤"]
  O --> F["파일 저장"]
  F --> A["자동 압축: 직후 합치기"]
  A --> P["OPTIMIZE: 정기 정리"]
```

## 예시
스트리밍은 최적화된 쓰기+자동 압축, 일일 배치는 OPTIMIZE 예약이라는 식의 조합.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 쓰기 시점 | 지연 증가, 파일 처음부터 큼 |
| 쓰기 후 | 쓰기는 빠르나 정리가 따로 필요 |

## 더 읽을거리
- [Databricks: Tune file size](https://docs.databricks.com/aws/en/delta/tune-file-size) — 직접 읽음.
