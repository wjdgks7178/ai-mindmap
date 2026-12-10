# 동기 압축과 쓰기 지연

> 자동 압축은 쓰기 작업이 끝난 뒤 **같은 클러스터에서 동기적으로** 실행되므로, 그만큼 쓰기 작업의 총 시간이 늘 수 있다.

## 쉽게 말하면
택배 상자를 포장한 직후 같은 사람이 상자를 정리까지 하면 퇴근이 늦어진다. 정리를 별도 팀에 맡기면(백그라운드) 퇴근이 빠르다.

## 자세히
(Databricks 문서 직접 확인.)
- 자동 압축: 쓰기 성공 후 쓰기를 수행한 클러스터에서 **동기** 실행.
- 최적화된 쓰기(optimized write)는 쓰기 전에 데이터를 셔플하므로 쓰기 지연이 늘 수 있다.
- 대안: Unity Catalog 관리형 테이블에서 백그라운드 자동 압축으로 이전 — 클러스터·노트북의 `autoCompact.enabled` 설정을 제거하고 테이블 속성을 `UNSET`한다.
  `ALTER TABLE t UNSET TBLPROPERTIES (delta.autoOptimize.autoCompact)`
- [예측 최적화](#predictive-optimization)를 쓰면 유지보수를 플랫폼이 맡는다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant J as 쓰기 잡
  participant C as 같은 클러스터
  J->>C: 데이터 쓰기 성공
  C->>C: 자동 압축 (동기)
  C-->>J: 압축 후 잡 종료
```

## 예시
스트리밍 마이크로배치마다 압축이 돌면 배치 지연이 길어지는지 모니터링한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 동기 압축 | 쓰기 클러스터에서 실행 |
| 백그라운드 압축 | 별도 유지보수로 실행 |

## 더 읽을거리
- [Databricks: Tune file size](https://docs.databricks.com/aws/en/delta/tune-file-size) — 직접 읽음.
