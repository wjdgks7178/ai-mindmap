# InMemoryMetricsRepository

> Deequ 지표를 메모리의 동시성 해시맵에 보관하는 가장 단순한 저장소. 프로세스가 끝나면 사라지므로 실험·예제·테스트용이다.

## 쉽게 말하면
칠판에 적어 두는 메모다. 수업 중에는 보이고 비교할 수 있지만 교실 불을 끄면 지워진다. 기록을 오래 보관해야 한다면 파일철([FileSystemMetricsRepository](#filesystem-metrics-repository))이 필요하다.

## 자세히
(Deequ 소스 `InMemoryMetricsRepository.scala`, master, 2026-12-07에 읽음. 실행하지 않음.)
- **구현**: 소스 주석은 "동시성 해시맵(`ConcurrentHashMap`)에 기반한 단순 저장소"라고 설명한다. 키는 `ResultKey`, 값은 `AnalysisResult`.
- **저장(`save`)**: 성공한 지표만 걸러 `AnalysisResult(resultKey, 성공 지표)`를 `put`한다. 같은 `ResultKey`로 저장하면 값이 교체된다.
- **조회**: `loadByKey(resultKey)`는 **정확히 같은 키**로 저장된 `AnalyzerContext`를 `Option`으로 반환한다. 기간·태그 조회는 `load()`로 빌더를 얻어 쓴다.
- **수명**: 프로세스(JVM) 안에서만 유지된다. 실행 사이에 이력을 남기려면 영속 저장소가 필요하다(구조에서 도출).
- **적합한 용도**(해석): 단위 테스트, 노트북에서 이상 탐지 동작 시연, 한 번의 실행 안에서 이전 지표와 비교하는 예제. 운영 이력용으로는 부적합.
- Deequ 이상 탐지 예제 문서는 이 저장소로 이상 탐지를 시연한다고 알려져 있다(앞선 글의 문서 읽기 기반). → [Deequ 이상 탐지 검사](#deequ-anomaly-check)

## 그림으로 보기
```mermaid
flowchart LR
    S["save(ResultKey, 지표)"] --> M["ConcurrentHashMap<br/>메모리"] --> L["loadByKey · load()"]
    P["프로세스 종료"] --> X["모두 사라짐"]
```

```mermaid
flowchart TB
    U["용도"] --> T["테스트·시연: 메모리"]
    U --> O["운영 이력: 파일·DB"]
```

## 예시
- 한 노트북 세션에서 같은 데이터에 어제·오늘 두 번 검증을 돌려 두 `ResultKey`로 저장 후 비교(시연).
- 단위 테스트에서 이상 탐지 규칙 로직 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| InMemory | 메모리, 휘발성 |
| [FileSystem](#filesystem-metrics-repository) | 파일에 영속 |
| `loadByKey` | 정확히 같은 키 1건 |
| `load()` 빌더 | 태그·기간으로 여러 건 |

## 더 읽을거리
- [InMemoryMetricsRepository.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/repository/memory/InMemoryMetricsRepository.scala) — 구현
