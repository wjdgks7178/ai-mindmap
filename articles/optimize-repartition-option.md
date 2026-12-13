# OPTIMIZE repartition 옵션

> `spark.databricks.delta.optimize.repartition.enabled=true`로 두면 `OPTIMIZE`가 파일을 합칠 때 `coalesce(1)` 대신 `repartition(1)`을 써서, **작은 파일이 아주 많을 때 더 나은 성능**을 낼 수 있다(Delta Lake 문서).

## 쉽게 말하면
수천 장의 쪽지를 파일철 한 권에 모을 때, (A) 쪽지를 한 사람 책상으로 곧장 몰아 모든 일을 그 사람이 하게 하는 방식과 (B) 여러 사람이 먼저 쪽지를 읽고 분류한 뒤 한 책상으로 보내는 방식이 있다. (A)가 `coalesce(1)`, (B)가 `repartition(1)`에 해당하는 비유다.

## 자세히
(Delta Lake 공식 문서 "Optimizations" 의 Compaction 절을 직접 읽었다.)
- **문서가 말하는 것**: Compaction(bin-packing) 노트에서 "이 세션 설정을 true로 하면 많은 작은 파일을 합칠 때 `coalesce(1)` 대신 `repartition(1)`을 써서 성능이 좋아진다"고 한다. **원리는 문서에 설명되지 않는다.**
- **일반 지식(Spark 의미론, 문서 밖)**: `coalesce(n)`은 셔플 없이 파티션을 합치므로, 그 앞단 계산도 합쳐진 파티션 수만큼의 작업으로 돌아 병렬성이 줄 수 있다. `repartition(n)`은 셔플을 넣어 앞단은 원래 병렬성으로 돌고, 셔플 뒤에 n개 파티션이 된다. 그래서 읽을 파일이 많을 때 후자가 유리할 수 있다. 실제 효과는 데이터·클러스터에 달렸고 이 글은 측정하지 않았다.
- **같은 문서의 다른 사실**: bin-packing은 **멱등**(두 번 돌려도 두 번째는 효과 없음)이고 Z-ordering은 멱등이 아니다. OPTIMIZE 수준의 `maxFileSize`/`minFileSize` 설정은 그 페이지에 없고, 크기 관련 설정은 auto compaction용(`autoCompact.maxFileSize`, `autoCompact.minNumFiles`)이다.
- **쓸 때(일반 원칙)**: 기본값(false)으로 `OPTIMIZE`가 느리거나 작은 파일이 수만 개일 때 켜 보고, 전후 소요 시간·결과 파일 수를 비교한다. 켠 설정은 세션이 끝나면 사라지므로 작업 스크립트에 함께 적는다.

## 그림으로 보기
```mermaid
flowchart LR
  F["작은 파일 N개"] --> R["읽기 단계<br/>병렬"]
  R --> C1["coalesce 1: 셔플 없이 합침"]
  R --> C2["repartition 1: 셔플 후 합침"]
  C1 --> O["큰 파일"]
  C2 --> O
```
```mermaid
flowchart TD
  S["SET repartition.enabled = true"] --> OPT["OPTIMIZE table"]
  OPT --> M["측정: 시간·파일 수 비교"]
```

## 예시
```sql
SET spark.databricks.delta.optimize.repartition.enabled = true;
OPTIMIZE events WHERE date >= '2026-12-01';
```
- 같은 테이블 복사본 둘에 설정을 켜고 끈 채 `OPTIMIZE`를 돌려 시간을 비교하는 실습을 설계한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `coalesce(n)` | 셔플 없이 파티션 병합(기본 동작) |
| `repartition(n)` | 셔플로 재분배(이 옵션을 켰을 때) |
| [OPTIMIZE](#delta-optimize-compaction) | 작은 파일 압축 명령 본체 |
| [Optimized Write](#optimized-write) | 쓰기 시점에 예방 |
| [Auto compaction](#auto-compaction) | 쓰기 직후 자동 압축 |

## 더 읽을거리
- [Delta Lake Optimizations — docs.delta.io](https://docs.delta.io/optimizations-oss/) — 설정 문구와 멱등성(직접 읽음)
