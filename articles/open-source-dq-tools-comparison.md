# 오픈소스 품질 도구 비교

> 데이터 품질 검사를 자동화하는 오픈소스 도구(Deequ·dbt·Great Expectations·Soda Core·MobyDQ·Apache Griffin)는 규칙을 쓰는 언어, 실행 위치, 강점이 달라서 "무엇이 최고인가"보다 "어느 층에 어느 도구를 쓰나"로 고른다.

## 쉽게 말하면
공항 보안 검색대에 금속탐지기, X선, 마약 탐지견이 따로 있는 것과 같다. 모두 "위험물 검사"지만 서 있는 자리와 잘 잡는 물건이 다르다. 하나로 다 하려 하기보다 단계마다 알맞은 검사를 둔다.

## 자세히
(arXiv 2407.18649 논문과 dev.to 비교 글을 직접 열어 읽었다. dev.to는 개인 블로그라 의견 성격이 있다. 논문은 도구별 라이선스를 적지 않았다.)
- **dbt tests**: YAML + SQL/Jinja. `dbt build` 안에서 웨어하우스 위로 돈다. dbt를 이미 쓰면 추가 전환이 없고 실패하면 하위 모델이 멈춘다. 웨어하우스 안에서만 돌고 이상치 탐지는 약하다는 평가.
- **Great Expectations(GX)**: Python. Expectation → Suite → Checkpoint 구조, `expect_column_values_to_be_in_set` 같은 이름의 검사 라이브러리, Data Docs HTML 리포트. 웨어하우스에 적재하기 전 수집 단계 검사에 쓰기 좋다. 초기 설정이 무겁다는 평.
- **Soda Core**: SodaCL(YAML). `missing_count`·`freshness`·`reconciliation` 등. 선언적이고 여러 소스를 아우르며 freshness·이상 탐지 문구가 내장. 커뮤니티가 작고 고급 기능은 Soda Cloud나 사용자 SQL이 필요하다는 평.
- **Deequ·Apache Griffin**: Apache Spark 기반. 논문에 따르면 Griffin은 Spark 데이터프레임 둘을 대상으로 SQL 유사 식으로 규칙을 정의하고, Deequ는 저장한 지표에 임계값을 걸어 이상 탐지를 한다(주로 배치).
- **MobyDQ**: `validity`·`completeness`·`freshness`·`latency` 내장. validity는 SQL 식을 받는다.
- **공통 한계(논문)**: 대부분의 오픈소스 도구는 스트리밍 데이터를 다루지 않는다.
- **층 나누기(블로그 제안)**: 변환 층 = dbt, 수집 시점 = GX, freshness·이상·교차 소스 = Soda.

## 그림으로 보기
```mermaid
flowchart LR
  S["원천 시스템"] --> I["수집<br/>GX 단언"]
  I --> W["웨어하우스"]
  W --> T["변환<br/>dbt tests"]
  T --> M["마트"]
  W -.-> F["Soda: freshness·교차 소스"]
```
```mermaid
flowchart TD
  Q{"Spark를 쓰나?"} -->|"예"| D["Deequ·Griffin"]
  Q -->|"아니오"| R{"dbt를 쓰나?"}
  R -->|"예"| B["dbt tests"]
  R -->|"아니오"| P["GX 또는 Soda"]
```

## 예시
- dbt 팀: `not_null`·`unique`·`relationships`를 모델 YAML에 붙여 매 빌드마다 검사.
- 수집 파이프라인: 파일 적재 전에 GX로 열 존재·형식을 단언하고 실패하면 적재 중단.
- 교육 소재: 같은 규칙 "이메일은 비어 있지 않다"를 세 도구 문법으로 써 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| dbt tests | 웨어하우스 안, SQL 중심 |
| GX | Python, 수집 시점 단언 |
| Soda Core | 선언적 YAML, 교차 소스·freshness |
| [도구별 기능 이름 차이](#dq-tool-function-naming) | 같은 검사의 이름이 다른 문제 |
| [특성-검사 다대다 대응](#dq-many-to-many-mapping) | 검사와 특성의 N:M 관계 |

## 더 읽을거리
- [A survey of open-source data quality tools (arXiv 2407.18649)](https://arxiv.org/html/2407.18649v1) — 6개 도구의 기능과 한계(직접 읽음).
- [Great Expectations vs dbt tests vs Soda Core (dev.to)](https://dev.to/gowthampotureddi/data-quality-frameworks-great-expectations-vs-dbt-tests-vs-soda-core-11pc) — 층별 선택 가이드(블로그 의견, 직접 읽음).
