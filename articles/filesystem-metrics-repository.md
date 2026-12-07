# FileSystemMetricsRepository

> Deequ의 검사 지표(메트릭)를 JSON 파일로 디스크·HDFS·S3 같은 파일시스템에 저장하고 읽는 지표 저장소 구현.

## 쉽게 말하면
매일 찍은 건강검진 결과를 하나의 파일철에 계속 쌓아 두는 것이다. 철이 파일시스템 위에 있으니 프로그램을 껐다 켜도 기록이 남는다. 같은 날짜·라벨로 다시 저장하면 이전 기록을 덮어쓴다.

## 자세히
(Deequ 소스 `FileSystemMetricsRepository.scala`, master, 2026-12-07에 읽음. 실행은 하지 않았다.)
- **생성**: `new FileSystemMetricsRepository(session: SparkSession, path: String)`. 경로의 Hadoop 파일시스템에 읽고 쓴다(소스가 `org.apache.hadoop.fs.FileSystem`을 사용, 그래서 HDFS·S3 등 Hadoop 호환 스토리지가 가능하다고 해석).
- **시작할 때**: `loadAllResults()`로 해당 경로의 JSON을 읽어 `AnalysisResultSerde.deserialize`로 복원하고, 파일이 없으면 빈 목록으로 시작한다.
- **저장(`save`)**: ① 지표 중 **성공한 것만** 남기고(`metric.value.isSuccess`), ② 기존 결과에서 **같은 ResultKey인 항목을 제외**한 뒤 새 결과를 이어 붙이고, ③ 전체를 JSON으로 직렬화해 파일을 다시 쓰고 ④ 메모리 캐시를 갱신한다. 즉 같은 `ResultKey`로 저장하면 이전 값이 **교체**된다.
- **쓰기 방식 주의**(소스에서 읽은 구조, 해석): 매번 전체 결과를 다시 써서 기록이 쌓일수록 쓰기 비용이 커지고, 여러 작업이 동시에 같은 파일을 쓰면 충돌할 수 있다.
- **ResultKey**: `ResultKey(타임스탬프, 태그 Map)`. 태그로 환경·테이블 같은 라벨을 붙인다. → [ResultKey 태그](#result-key-tags)
- **조회**: `load()`로 조회 빌더를 얻어 태그·기간으로 거른다. → [withTagValues 필터](#with-tag-values-filter)
- **메모리 버전과 비교**: [InMemoryMetricsRepository](#in-memory-metrics-repository)는 프로세스가 끝나면 사라진다.

## 그림으로 보기
```mermaid
flowchart LR
    R["검증 실행"] --> S["save(ResultKey, 지표)"] --> J["JSON 파일 전체 재작성<br/>디스크·HDFS·S3"]
    J --> L["다음 실행에서 load"]
```

```mermaid
flowchart TB
    S2["save"] --> A["성공 지표만 남김"] --> B["같은 키 기존 결과 제거"] --> C["새 결과 추가"] --> D["파일에 쓰기"]
```

## 예시
- 매일 밤 배치에서 `useRepository(new FileSystemMetricsRepository(spark, "s3://bucket/metrics.json"))`(경로는 예시, 실행해 보지 않음)로 지표를 누적해 이상 탐지 기준 이력으로 쓴다.
- 같은 날 재실행하면 같은 키의 결과가 교체되어 중복이 쌓이지 않는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FileSystemMetricsRepository | 파일에 영속 저장 |
| [InMemoryMetricsRepository](#in-memory-metrics-repository) | 메모리, 임시 |
| 데이터베이스 | 동시성·질의에 강함, Deequ 기본 제공 아님 |
| 로그 파일 | 지표의 구조화 JSON이 아님 |

## 더 읽을거리
- [FileSystemMetricsRepository.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/repository/fs/FileSystemMetricsRepository.scala) — 저장·로드 구현
