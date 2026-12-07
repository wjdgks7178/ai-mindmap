# 라벨 기반 보고

> DQDL 라벨을 기준으로 규칙 결과를 집계해 팀별·중요도별·주기별 데이터 품질 보고서를 만드는 방법.

## 쉽게 말하면
점검 항목마다 "담당팀"과 "중요도" 스티커를 붙여 두면, 결과를 모아서 "재무팀 항목 중 몇 개 실패" 또는 "중요도 높음 중 실패 목록"을 바로 뽑을 수 있다. 라벨은 그 분류 기준이다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」 Labels 절, 2026-12-07 열람. 실행하지 않음.)
- **문서의 용도**: 라벨별로 결과를 조회해 특정 범주의 실패 규칙을 찾고, 팀·도메인별 규칙 결과 개수를 세고, 이해관계자별 맞춤 보고서를 만든다. 예: 재무팀 규칙에 `"team=finance"`를 붙여 재무팀 전용 품질 지표 보고서, 우선순위 높은 규칙에 `"criticality=high"`를 붙여 복구 우선순위 결정.
- **데이터 출처**: 규칙 결과와 API 응답의 `RuleResults[].Labels`(항상 제공), 행 단위 결과(옵션 활성 시). → [행 수준 결과의 라벨](#labels-row-level-results)
- **API 응답 예(문서)**: `RuleResults` 각 항목에 `Name`, `Description`, `Result`(PASS/FAIL), `EvaluatedMetrics`, `EvaluatedRule`, `Labels`가 있고 응답 최상위에 `Score`(예: 0.666…)가 있다.
- **보고 설계 예**(해석):
  1. 입력: 결과 목록(규칙 이름·Result·Labels)
  2. 집계: `Labels.team`별 PASS/FAIL 개수와 통과율, `Labels.criticality=high`인 FAIL 목록
  3. 출력: 팀별 표, 우선 복구 목록
- **직접 확인**(이 루틴, 간단한 파이썬으로 문서의 API 응답 구조를 흉내 낸 집계): 아래 "예시"의 코드는 문서의 필드 구조를 가정한 것이며 AWS에서 실행한 것은 아니다.
- 라벨 키 이름과 값은 대소문자를 구분하므로 이름 규칙을 통일해야 집계가 갈라지지 않는다. → [라벨 제약](#label-constraints)

## 그림으로 보기
```mermaid
flowchart LR
    R["규칙 결과 + Labels"] --> G["라벨별 그룹핑"] --> T["팀별 통과율 표"]
    G --> H["중요도 high 실패 목록"]
```

```mermaid
flowchart TB
    L["team=finance"] --> A["재무팀 보고서"]
    L2["criticality=high"] --> B["우선 복구 대상"]
```

## 예시
```python
from collections import Counter
res=[{"Result":"FAIL","Labels":{"team":"finance"}},
     {"Result":"PASS","Labels":{"team":"finance"}},
     {"Result":"FAIL","Labels":{"team":"sales"}}]
c=Counter((r["Labels"]["team"],r["Result"]) for r in res)
```
- 위 구조는 문서의 `RuleResults`/`Labels` 형태를 단순화한 가정이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 라벨 기반 보고 | 라벨로 집계·분류 |
| 전체 Score | 규칙셋 전체 통과 비율 |
| 규칙별 Result | 개별 PASS/FAIL |
| 라벨 설계 | 보고를 가능하게 하는 선행 작업 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — Labels 활용과 API 응답 예
