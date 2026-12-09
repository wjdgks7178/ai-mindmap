# OpenLineage facet

> OpenLineage 이벤트의 Run·Job·Dataset에 붙이는, 이름이 있는 작은 메타데이터 조각. 핵심 구조는 단순하게 두고 스키마·품질·SQL·통계 같은 정보를 필요한 만큼 덧붙이게 하는 확장 장치다.

## 쉽게 말하면
택배 송장에 기본 칸(보내는 사람, 받는 사람)은 고정이고, "깨지기 쉬움", "냉장" 같은 스티커를 필요할 때 붙인다. facet이 이 스티커다. 어떤 스티커를 붙일지는 자유롭지만 이름 규칙이 있어 서로 충돌하지 않는다.

## 자세히
OpenLineage 공식 문서(Facets, Object model; 2026-12 열람)에서 확인한 내용이다.
- **정의**: facet은 이름으로 식별되는 원자적 메타데이터 조각으로, 이벤트의 **Run·Job·Dataset(입력 또는 출력)** 에 붙는다. 범주는 네 가지: job(어떤 활동이 실행됐나), run(어떻게 실행됐나), inputs(무엇을 썼나), outputs(결과).
- **표준 facet 예(object model 문서)**: Job: `sourceCodeLocation`, `sourceCode`. Run: `nominalTime`, `parent`, `errorMessage`, `sql`. Dataset: `schema`, `dataSource`, `lifecycleStateChange`, `version`. 입력 데이터셋은 `dataQualityMetrics`, `dataQualityAssertions`를, 출력 데이터셋은 `outputStatistics`를 붙일 수 있다.
- **사용자 정의 facet 규칙**:
  - **접두사**: 정의한 프로젝트 이름 기반의 고유 접두사를 쓴다(표준 facet과 충돌 방지).
  - **이름**: facet 타입은 `{접두사}{이름}{엔티티}Facet`(파스칼 표기), 엔티티 위의 키는 `{접두사}_{이름}`(스네이크 표기). 예: `BigQueryStatisticsJobFacet`은 키 `bigQuery_statistics`.
  - **`_schemaURL`**: 각 사용자 정의 facet이 자신의 스키마 버전을 JSON 포인터로 가리킨다. URL은 불변이어야 하므로 브랜치 이름이 아니라 git SHA를 쓰고, 스키마 버전마다 정식 URL은 하나여야 한다.
  - **교체**: 같은 엔티티에 같은 이름의 facet을 다시 보내면 이전 것이 **통째로 교체**된다.
  - **승격**: 사용자 정의 facet이 널리 쓰이면 사양에 추가되어 표준 facet이 될 수 있다.
- **AI·ML에서의 쓰임(일반 해석)**: 학습 실행 Run에 하이퍼파라미터·git 커밋 facet, 출력 데이터셋에 임베딩 모델 버전·통계 facet을 사용자 정의로 붙이면 모델-데이터 연결이 추적된다. 접두사로 팀 이름을 쓴다.
- **주의**: 민감 정보(SQL의 값, 개인정보)를 facet에 넣지 않는다. 이 문서는 `_producer` 필드를 언급하지 않아(이벤트 최상위 `producer`만 확인) 해당 부분은 확인하지 못했다.

## 그림으로 보기
```mermaid
flowchart TD
E["RunEvent"] --> R["Run + facets: nominalTime·parent·errorMessage·sql"]
E --> J["Job + facets: sourceCode·sourceCodeLocation"]
E --> I["입력 Dataset + facets: schema·dataQualityMetrics"]
E --> O["출력 Dataset + facets: schema·outputStatistics"]
X["사용자 정의 facet: 접두사_이름 + _schemaURL"] -.-> R
```

## 예시
```json
"outputs":[{"namespace":"s3://lake","name":"features/daily",
 "facets":{"schema":{"fields":[{"name":"user_id","type":"STRING"}]},
           "acme_embedding":{"model":"embed-v3","_schemaURL":"https://example.com/schemas/<git-sha>#/defs/AcmeEmbeddingDatasetFacet"}}}]
```
(`acme_embedding`은 가상의 사용자 정의 facet이며 형식 예시다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| facet | 이벤트 객체에 붙는 확장 메타데이터 |
| [RunEvent](#openlineage-run-event) | facet을 실어 나르는 이벤트 |
| 태그·라벨 | 단순 문자열(facet은 구조·스키마가 있음) |
| 데이터 카탈로그 메타데이터 | 사람이 관리하는 설명(facet은 실행 시 자동 발행) |

## 더 읽을거리
- [OpenLineage: Facets](https://openlineage.io/docs/spec/facets/) — 사용자 정의 facet 규칙과 `_schemaURL`
- [OpenLineage: Object Model](https://openlineage.io/docs/spec/object-model/) — Job·Run·Dataset의 표준 facet
