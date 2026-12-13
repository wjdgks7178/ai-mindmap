# optimizeWrite.binSize

> `spark.databricks.delta.optimizeWrite.binSize`는 Optimized Write가 **출력 파일 하나를 메모리에서 얼마 크기로 맞출지** 정하는 목표값이다. 오픈소스 Delta Lake 문서의 기본값은 512MiB다.

## 쉽게 말하면
택배 상자에 물건을 모아 담을 때 "상자 하나에 대략 몇 kg까지 담을까"를 정하는 숫자다. 너무 작게 잡으면 상자(파일)가 많아지고, 너무 크게 잡으면 상자 하나를 채우는 데 오래 걸리고 한 번에 읽을 때 부담이 커진다.

## 자세히
(Delta Lake 공식 문서 "Optimizations"와 Databricks "Tune file size" 문서를 직접 읽었다. 값은 배포판마다 다르다.)
- **정의(Delta OSS 3.1.0+ 문서)**: 출력 파일당 **메모리상(in-memory, 압축 전)** 목표 크기. 기본 **512MiB**. 기능 자체는 기본 꺼짐이므로 켜야 의미가 있다.
- **디스크 크기와 다르다(해석)**: 메모리상 크기 기준이라 Parquet으로 압축된 실제 파일은 그보다 훨씬 작을 수 있다. 파일이 "작게 나온다"고 해서 곧바로 값을 낮추지 말고 결과 파일 크기를 확인한다.
- **다른 배포판의 숫자는 다르다**: Databricks의 Optimized Write 문서는 `true`일 때 목표 파일 크기를 **128MB**로 적는다. Auto compaction의 목표도 128MB다. Synapse·Fabric 등 다른 플랫폼은 각자의 설정 키와 기본값을 쓴다(검색 결과로 확인, 문서 본문은 열어 보지 않음). 그러니 "기본값이 얼마냐"는 **플랫폼 이름과 버전과 함께** 기록한다.
- **언제 바꾸나(일반 원칙)**: 파티션 수가 많고 데이터가 적으면 값을 낮춰도 파일 수는 파티션 수 아래로 못 내려간다. 파티션이 크고 파일이 너무 크면 낮추고, 너무 작으면 올린다. 바꾼 뒤 `DESCRIBE DETAIL`의 파일 수·평균 크기로 효과를 측정한다.
- **함께 쓰는 설정**: [셔플 한도](#optimize-write-shuffle-limits)(`numShuffleBlocks`, `maxShufflePartitions`)가 최대 reducer 수를 제한하므로 binSize만 바꿔서는 한계가 있다.

## 그림으로 보기
```mermaid
flowchart LR
  D["쓰기 전 데이터"] --> B{"binSize 기준<br/>메모리 크기로 묶기"}
  B --> F1["파일 1"]
  B --> F2["파일 2"]
  B --> F3["파일 N"]
```
```mermaid
flowchart TD
  S["binSize 작게"] --> S1["파일 많음·쓰기 빠름"]
  L["binSize 크게"] --> L1["파일 적음·셔플·메모리 부담"]
```

## 예시
```sql
SET spark.databricks.delta.optimizeWrite.enabled = true;
SET spark.databricks.delta.optimizeWrite.binSize = 268435456;  -- 256MiB, 바이트 단위(문서 단위 확인 필요)
```
- 값을 바꾸기 전후로 같은 입력을 써서 파일 수·평균 크기를 비교하는 작은 실험을 설계해 본다. (단위는 배포판 문서로 확인한다. 이 글은 단위를 직접 검증하지 못했다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [Optimized Write](#optimized-write) | 쓰기 중 셔플로 파일 수를 줄이는 기능 본체 |
| binSize | 그 기능의 목표 파일 크기 설정 |
| [Auto compaction](#auto-compaction) | 쓰기 후 합치기. 별도의 목표 크기(128MB 기본) |
| [OPTIMIZE](#delta-optimize-compaction) | 사후 정리 명령 |

## 더 읽을거리
- [Delta Lake Optimizations — docs.delta.io](https://docs.delta.io/optimizations-oss/) — binSize 기본값 512MiB(직접 읽음)
- [Tune file size — Databricks](https://docs.databricks.com/aws/en/delta/tune-file-size) — 128MB 목표, 켜는 방법(직접 읽음)
