# 도구별 기능 이름 차이

> 같은 데이터 품질 검사가 도구마다 다른 이름으로 불리고(conformance·compliance·validity), 같은 이름이 도구마다 다른 검사를 뜻하기도 한다. 그래서 "이 도구는 완전성을 지원하나?"를 이름만으로 판단하면 틀린다.

## 쉽게 말하면
"짜장면"을 어떤 가게는 "자장면", 어떤 가게는 "블랙누들"이라 부르고, 어떤 가게의 "곱빼기"는 양이 두 배지만 다른 가게는 면만 두 배인 것과 같다. 메뉴 이름이 아니라 **실제로 무엇을 계산하는지**를 봐야 한다.

## 자세히
(arXiv 2407.18649 "A survey of open-source data quality tools"를 직접 열어 읽었다. 도구 6개를 비교한 2024년 논문이며, 차원 대응은 논문 본문 기준이고 표 파싱이 불완전해 근사치다.)
- **이름이 다른데 같은 기능**: 레코드 규칙 검사를 conformance·compliance·validity라고 부르는데 논문 저자들은 모두 같은 기능이라고 본다. 현재성은 freshness·recency·timeliness로도 불린다.
- **이름이 같은데 다른 기능**: "completeness"가 어떤 도구에선 행 수, 어떤 도구에선 NULL 여부다. MobyDQ의 completeness는 원천과 대상의 측정값 비교다. freshness는 현재 시각 기준, latency는 원천의 최신 타임스탬프 기준으로 구분된다.
- **도구별 대표 함수명(논문 표 기준)**:
  - Deequ: `hasCompleteness`, `isUnique`, `hasPattern`, `isContainedIn`
  - dbt Core: `not_null`, `unique`, `accepted_values`, `relationships`, `recency`
  - Great Expectations: `expect_column_values_to_not_be_null`, `expect_column_values_to_match_regex`, `expect_column_values_to_be_in_set`
  - Soda Core: `missing_count`, `invalid_percent`, `duplicate_count`, `freshness`, `reconciliation`
  - MobyDQ: `validity`, `completeness`, `freshness`, `latency`
  - Apache Griffin: `completeness`, `duplication`, `accuracy`, `schema_conformance`
- **실무 대응(일반 원칙)**: 팀 용어집에 "우리가 말하는 완전성 = 이 도구의 이 함수"를 표로 만들어 두고, 도구를 바꿔도 규칙의 **의도**가 유지되게 한다.

## 그림으로 보기
```mermaid
flowchart LR
  I["의도: 형식 규칙 검사"] --> A["Soda: invalid_percent"]
  I --> B["GX: match_regex"]
  I --> C["MobyDQ: validity"]
  I --> D["Griffin: schema_conformance"]
```
```mermaid
flowchart TD
  N["이름 completeness"] --> T1["도구 A: 행 수"]
  N --> T2["도구 B: NULL 여부"]
  N --> T3["MobyDQ: 원천·대상 비교"]
```

## 예시
- "전화번호 형식 검사"를 dbt에선 `accepted_values`나 정규식 테스트, GX에선 `match_regex`, Soda에선 `invalid_percent`로 쓴다. 이름은 달라도 같은 규칙이다.
- 교육 소재: 도구 3개의 공식 문서 함수명을 나눠 주고 "같은 의도끼리 줄 긋기" 활동.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기능 이름 차이 | 도구마다 용어가 다름 |
| [특성-검사 다대다 대응](#dq-many-to-many-mapping) | 한 검사가 여러 특성에 걸침 |
| [특성별 측정 규칙](#quality-rule-per-characteristic) | 특성을 규칙으로 바꾸는 일 |
| [오픈소스 품질 도구 비교](#open-source-dq-tools-comparison) | 도구 6종의 특징 비교 |

## 더 읽을거리
- [A survey of open-source data quality tools (arXiv 2407.18649)](https://arxiv.org/html/2407.18649v1) — 6개 도구의 함수·차원 대응 표(직접 읽음).
- [Unfolding Data Quality Dimensions in Practice: A Survey (arXiv 2507.17507)](https://arxiv.org/html/2507.17507v1) — 7개 도구 후속 조사(제목·초록만 확인).
