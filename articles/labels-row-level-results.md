# 행 수준 결과의 라벨

> DQDL 라벨을 행 단위 결과 데이터프레임에도 표시하는 기능. 기본은 꺼져 있고 `rowLevelConfiguration.ruleWithLabels` 옵션으로 켠다.

## 쉽게 말하면
점검표(규칙 결과)에는 항상 "담당팀" 스티커가 붙어 있지만, 학생 개개인의 성적표(행 단위 결과)에는 기본적으로 스티커가 안 붙는다. 스티커를 성적표에도 붙이려면 따로 켜야 한다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」 Labels 절, 2026-12-07 열람. 실행하지 않음. 라벨은 AWS Glue ETL에서만 지원.)
- **기본 동작(문서)**: 라벨은 규칙 결과(rule outcomes)와 API 응답에는 항상 보인다. 행 단위 결과에서는 **기본적으로 비활성**이다.
- **켜는 법(문서 예)**: `EvaluateDataQuality.processRows(...)`의 `additionalOptions`에 `"rowLevelConfiguration.ruleWithLabels":"ENABLED"`를 지정한다. 문서 예시는 `"performanceTuning.caching":"CACHE_NOTHING"`, `"observations.scope":"ALL"`도 함께 넣었고, `publishingOptions`로 CloudWatch 지표·결과 게시를 켰다.
- **결과 형태**: 켜면 행 단위 결과 데이터프레임의 `DataQualityRulesPass`, `DataQualityRulesFail`, `DataQualityRulesSkip` 열에 규칙별 라벨이 포함된다.
- **API 응답**: `RuleResults` 객체의 새 필드 `Labels`에 항상 들어간다(예: `"Labels": {"frequency": "monthly", "foo": "bar"}`).
- **활용**(해석): 실패한 행을 팀별로 나눠 담당자에게 보내거나, 중요도(`criticality=high`) 라벨이 붙은 규칙을 어긴 행만 먼저 수정할 수 있다.
- **비용 주의**(해석): 행마다 라벨 문자열이 붙으면 출력 크기가 커질 수 있다. 문서가 성능 영향을 설명하지는 않았으므로 필요한 경우에만 켠다.
- 관련: [DQDL 기본 라벨](#dqdl-default-labels), [행 단위 결과](#row-level-results).

## 그림으로 보기
```mermaid
flowchart LR
    R["규칙 + 라벨"] --> O["규칙 결과: 항상 라벨 표시"]
    R --> A["API 응답: Labels 필드"]
    R --> W["행 단위: 옵션을 켜야 표시"]
```

```mermaid
flowchart TB
    O2["ruleWithLabels=ENABLED"] --> C["DataQualityRulesPass/Fail/Skip 열에 라벨"]
```

## 예시
- 실패 행 데이터프레임을 `team=finance` 라벨로 필터해 재무팀에 전달.
- 비활성 상태에서 `DataQualityRulesFail`에는 규칙 이름만, 활성화하면 라벨이 같이 나온다(해석).

## 헷갈리는 것과 비교
| 위치 | 라벨 표시 |
|---|---|
| 규칙 결과 | 항상 |
| API 응답 `Labels` | 항상 |
| 행 단위 결과 | 기본 꺼짐, 옵션으로 켬 |
| Data Catalog 기반 검사 | 라벨 미지원 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — Retrieving DQDL labels
