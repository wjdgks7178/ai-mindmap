# DQDL 기본 라벨

> 규칙셋 맨 위에 `DefaultLabels=[...]`로 한 번 적어 두면 모든 규칙에 자동으로 붙는 라벨.

## 쉽게 말하면
서류 뭉치 전체에 "2026년 12월분"이라는 스티커를 한 번만 붙이면 그 안의 모든 서류에 적용되는 것과 같다. 필요한 서류에만 다른 스티커를 더하거나 덮어쓸 수도 있다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」 Labels 절, 2026-12-07 열람. 실행하지 않음. 라벨은 AWS Glue ETL에서만 지원되고 Data Catalog 기반 검사에서는 지원되지 않는다.)
- **구문(문서 예)**:
```
DefaultLabels=["frequency"="monthly"]

Rules = [
    ColumnValues "col" > 21,
    RowCount > 0 with threshold > 0.8 labels=["foo"="bar"],
    ColumnValues "colA" in ["A", "B"] with threshold > 0.8 labels=["foo"="bar", "frequency"="daily"]
]
```
- **동작**: 첫 규칙은 기본 라벨 `frequency=monthly`만 갖는다. 둘째 규칙은 기본 라벨에 `foo=bar`가 더해진다. 셋째 규칙은 같은 키 `frequency`를 다시 써서 기본값을 `daily`로 **덮어쓰고** `foo=bar`를 더한다. 라벨은 key-value 쌍이라 같은 키가 규칙 라벨에서 우선한다.
- **활용(문서)**: 팀·도메인별(`team=finance`), 중요도별(`criticality=high`) 결과를 조회·집계해 보고서를 만든다.
- **조회**: 규칙 결과와 API 응답(`RuleResults`의 `Labels` 필드)에서는 항상 보이고, 행 단위 결과에서는 기본 비활성이며 `"rowLevelConfiguration.ruleWithLabels":"ENABLED"` 옵션으로 켠다.
- **설계 팁**(해석): 기본 라벨에는 대부분의 규칙에 공통인 값(주기·팀)만 두고, 예외만 규칙에서 덮어쓴다. 제약은 [라벨 제약](#label-constraints) 참고.

## 그림으로 보기
```mermaid
flowchart LR
    D["DefaultLabels: frequency=monthly"] --> R1["규칙 1: monthly"]
    D --> R2["규칙 2: monthly + foo=bar"]
    D --> R3["규칙 3: frequency=daily로 덮어씀 + foo=bar"]
```

```mermaid
flowchart TB
    L["라벨"] --> Q["결과 조회·집계"] --> Rp["팀별·중요도별 보고서"]
```

## 예시
- `DefaultLabels=["team"="finance"]`를 두고 긴급 규칙만 `labels=["criticality"="high"]` 추가.
- 월간 점검 규칙셋은 기본 `frequency=monthly`, 일일 점검 규칙만 덮어쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기본 라벨 | 규칙셋 전체에 자동 적용 |
| 규칙 라벨 | 개별 규칙에 추가·덮어쓰기 |
| 규칙 이름 | 규칙 식별용 이름 |
| 태그(AWS 리소스 태그) | 리소스 관리용, 다른 개념 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — Labels 구문과 조회
