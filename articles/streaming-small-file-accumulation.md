# 스트리밍의 작은 파일 누적

> 스트리밍 작업은 **마이크로배치마다 따로 커밋**하므로, 배치가 잦고 한 번에 들어오는 데이터가 적을수록 작은 파일이 계속 쌓인다. 대응은 트리거 간격 조정·Optimized Write·Auto compaction·정기 OPTIMIZE를 함께 쓰는 것이다.

## 쉽게 말하면
택배 기사가 물건이 올 때마다 곧바로 트럭을 출발시키면 트럭은 늘 반쯤 비어 있고 운행 기록(파일)만 산더미가 된다. 몇 분씩 모아 한 번에 출발하면 기록이 줄지만 배송은 그만큼 늦는다.

## 자세히
(Microsoft Fabric "Best practices for Structured Streaming"(문서 갱신일 2026-07-18)을 직접 읽었다. Fabric 기준이며 Databricks·OSS Spark에서도 같은 원리가 적용되나 설정 키는 다를 수 있다.)
- **원인(문서)**: "스트리밍 작업은 **각 마이크로배치가 독립적으로 커밋**하기 때문에 작은 파일이 자주 생긴다." 작은 파일은 메타데이터 부담을 키우고 이후 읽기를 느리게 한다.
- **대응 네 가지(문서)**
  1. **Optimize Write**를 켜서 쓰기 전에 파일 크기를 개선한다([Optimized Write](#optimized-write)).
  2. **트리거 간격**으로 입력을 모아 더 적은 수의 큰 커밋으로 만든다. 문서 예시는 `.trigger(processingTime="1 minute")`.
  3. 쿼리 필터에 맞고 **너무 많은 작은 디렉터리를 만들지 않는** 파티션 열을 고른다.
  4. 컴팩션 때문에 주기적으로 지연이 늘어도 되는 워크로드라면 **Auto compaction**을 켠다([Auto compaction](#auto-compaction)).
- **지연과 파일 크기의 맞교환(문서)**: "짧은 간격은 지연을 줄이지만 보통 커밋이 더 많고 파일이 더 작아진다." 신선도 목표에 맞는 간격으로 시작하고, 파일 크기와 배치 소요 시간을 보고 조정한다.
- **다른 운영 방식(문서)**: `availableNow` 트리거로 예약 실행하면 쌓인 입력을 한꺼번에 처리하고 멈춘다. 이때 배치가 커져 작은 파일이 덜 생긴다(해석). 같은 체크포인트로 다음 실행이 이어진다.
- **한계(해석)**: 위 설정을 해도 처리량이 크면 정리가 쓰기 속도를 못 따라갈 수 있다는 의견이 블로그에 있으나(검색 요약, 본문 미확인), 이 글은 검증하지 못했다.

## 그림으로 보기
```mermaid
flowchart LR
  S["이벤트 스트림"] --> MB["마이크로배치"]
  MB --> C["배치마다 커밋·파일 생성"]
  C --> SF["작은 파일 누적"]
  SF --> SLOW["메타데이터 증가·읽기 느려짐"]
```
```mermaid
flowchart TD
  P["작은 파일 누적"] --> A["트리거 간격 늘리기"]
  P --> B["Optimized Write"]
  P --> C["Auto compaction"]
  P --> D["정기 OPTIMIZE"]
  A -. 대가 .-> L["지연 증가"]
```

## 예시
```python
(events.writeStream.format("delta")
  .option("checkpointLocation", "Files/checkpoints/orders-to-silver")
  .partitionBy("event_date")
  .trigger(processingTime="1 minute")
  .toTable("silver_orders"))
```
- 하루 뒤 `DESCRIBE DETAIL`의 `numFiles`와 평균 크기를 보고, 트리거를 10초→1분으로 바꿨을 때 파일 수가 얼마나 줄었는지 비교하는 실습을 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [작은 파일 문제](#small-files-problem) | 현상 전체 |
| 스트리밍 누적 | 배치마다 커밋해서 생기는 원인 |
| [Optimized Write](#optimized-write) | 쓰기 전에 줄임 |
| [Auto compaction](#auto-compaction) | 쓰기 직후 합침 |
| [OPTIMIZE](#delta-optimize-compaction) | 사후 정리 명령 |

## 더 읽을거리
- [Best practices for Structured Streaming — Microsoft Fabric](https://learn.microsoft.com/en-us/fabric/data-engineering/structured-streaming-best-practices) — Delta 싱크 최적화 절(직접 읽음)
