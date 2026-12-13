# optimizeWrite 셔플 한도

> Optimized Write는 쓰기 전에 데이터를 셔플하므로, **셔플 블록 수와 출력 버킷(reducer) 수에 상한**이 있다. Delta OSS 문서 기준 `numShuffleBlocks` 기본 50,000,000, `maxShufflePartitions` 기본 2,000이다.

## 쉽게 말하면
택배 물류센터에서 물건을 상자별로 재분류할 때 분류대(reducer)가 2,000개뿐이고, 한 번에 다룰 수 있는 낱개 꾸러미(셔플 블록)도 5천만 개까지라고 정해 둔 것이다. 이 한도를 넘는 일감은 한도에 맞춰 뭉뚱그려 처리된다.

## 자세히
(Delta Lake 공식 문서 "Optimizations"의 Optimized Write 절을 직접 읽었다. Delta Lake 3.1.0 이상 기준이며 다른 배포판은 다를 수 있다.)
- `spark.databricks.delta.optimizeWrite.numShuffleBlocks`: 목표로 하는 **최대 셔플 블록 수**, 기본 **50,000,000**.
- `spark.databricks.delta.optimizeWrite.maxShufflePartitions`: 최대 **출력 버킷(reducer) 수**, 기본 **2,000**.
- 관련 설정: [binSize](#optimize-write-bin-size)(파일당 목표 메모리 크기, 기본 512MiB).
- **의미(해석)**: 문서는 이 값들의 내부 동작을 더 설명하지 않는다. 일반적으로 reducer 수가 상한이면 한 번의 쓰기가 만들 수 있는 출력 묶음 수가 제한되고, 데이터가 매우 크면 파일당 크기가 목표보다 커질 수 있다고 추정할 수 있으나 **이 글은 그 동작을 실험으로 확인하지 못했다.**
- **언제 건드리나(일반 원칙)**: 기본값으로 문제가 없으면 건드리지 않는다. 파티션 수가 아주 많은 대형 쓰기에서 셔플 실패·지연이 보일 때 먼저 파티션 설계를 의심하고, 그다음 한도를 조정한다.
- 문서에는 `maxShuffleBlockLimit`라는 설정이 없다(나오는 이름은 `numShuffleBlocks`). 블로그에서 이름이 다르게 쓰이면 공식 문서로 대조한다.

## 그림으로 보기
```mermaid
flowchart LR
  D["쓰기 데이터"] --> SH["셔플"]
  SH --> L1{"블록 수 ≤ 5천만?"}
  L1 --> L2{"reducer ≤ 2,000?"}
  L2 --> O["출력 파일"]
```
```mermaid
flowchart TD
  P["설정 3종"] --> A["binSize: 파일 크기"]
  P --> B["numShuffleBlocks: 블록 수"]
  P --> C["maxShufflePartitions: reducer 수"]
```

## 예시
```sql
SET spark.databricks.delta.optimizeWrite.maxShufflePartitions = 4000;
```
- 파티션이 수천 개인 테이블에 Optimized Write를 켜고 쓰기 시간이 늘면, 이 한도와 파티션 수를 함께 점검한다. (값은 예시이며 권장치가 아니다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [binSize](#optimize-write-bin-size) | 파일 하나의 목표 크기 |
| 셔플 한도 | 셔플 규모(블록·reducer) 상한 |
| [Optimized Write](#optimized-write) | 이 설정들이 속한 기능 |
| [작은 파일 문제](#small-files-problem) | 이 설정들이 줄이려는 문제 |

## 더 읽을거리
- [Delta Lake Optimizations — docs.delta.io](https://docs.delta.io/optimizations-oss/) — 설정 이름·기본값(직접 읽음)
