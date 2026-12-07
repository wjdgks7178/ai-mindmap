# withTagValues 필터

> Deequ 지표 저장소에서 `ResultKey`에 붙인 태그 값으로 저장된 지표를 골라 조회하는 필터. 결과를 DataFrame이나 JSON으로 받을 수 있다.

## 쉽게 말하면
보관함의 서류 겉면 스티커(태그)를 보고 "운영 환경 스티커가 붙은 것만 꺼내 줘"라고 하는 검색 조건이다.

## 자세히
(Deequ 소스 `MetricsRepositoryMultipleResultsLoader.scala`, master, 2026-12-07에 읽음. 실행하지 않음.)
- **조회 빌더의 메서드(소스)**:

| 메서드 | 역할 |
|---|---|
| `withTagValues(tagValues: Map[String, String])` | 태그 값으로 거르기 |
| `forAnalyzers(analyzers)` | 특정 분석기의 지표만 |
| `after(dateTime: Long)` / `before(dateTime: Long)` | 시간 범위 |
| `get()` | `Seq[AnalysisResult]` 반환 |
| `getSuccessMetricsAsDataFrame(sparkSession, withTags)` | 성공 지표를 DataFrame으로 |
| `getSuccessMetricsAsJson(withTags)` | 성공 지표를 JSON 문자열로 |

- **체이닝**: `repository.load().withTagValues(Map("env" -> "prod")).after(t0).getSuccessMetricsAsDataFrame(spark, Seq("env"))` 같은 식으로 이어 붙인다(메서드 이름·시그니처는 소스에서 확인, 위 호출 줄은 시그니처로 조합한 예시이며 실행해 보지는 않았다).
- **`withTags` 인자**: 결과 DataFrame/JSON에 포함시킬 태그 열을 지정한다(시그니처의 `withTags: Seq[String]`에서 해석).
- **태그 설계**: 태그 키를 팀이 정해 두지 않으면 같은 데이터에 `Env`, `env`, `environment`가 섞여 필터가 비는 일이 생긴다(해석). → [ResultKey 태그](#result-key-tags)
- **활용**: 환경별·테이블별 지표 이력을 뽑아 대시보드나 [이상 탐지](#deequ-anomaly-check)의 입력으로 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    R["저장소 load()"] --> T["withTagValues"] --> A["after / before"] --> G["get / DataFrame / JSON"]
```

```mermaid
flowchart TB
    K["ResultKey 태그: env=prod, table=orders"] --> F["필터 env=prod"] --> O["prod 지표만"]
```

## 예시
- 최근 30일 `env=prod` 지표 이력을 DataFrame으로 뽑아 완전성 추이를 그린다.
- 테이블별 태그로 서로 다른 데이터셋의 지표를 한 저장소에 섞어 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| withTagValues | 태그로 거르기 |
| `after/before` | 시간으로 거르기 |
| forAnalyzers | 지표 종류로 거르기 |
| `loadByKey` | 정확히 같은 키 1건 |

## 더 읽을거리
- [MetricsRepositoryMultipleResultsLoader.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/repository/MetricsRepositoryMultipleResultsLoader.scala) — 조회 빌더 메서드
