# 조건부 규칙 설계

> 특정 조건을 만족하는 행에만 필수 규칙을 적용하도록 `where` 절로 규칙 범위를 좁히는 설계.

## 쉽게 말하면
"한국 주소에는 우편번호가 필수"는 모든 사람에게 적용되는 규칙이 아니라 한국에 사는 사람에게만 적용된다. 이런 "조건 있는 필수"를 표현하는 것이 조건부 규칙이다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」 Where Clause 절, 2026-12-07 열람. 규칙은 문서 예시를 응용한 것이며 실행하지 않았다.)
- **문서의 예**: `Completeness "colA" > 0.5 where "colB = 10"`(colB가 10인 행에서만 colA 완전성 검사), `ColumnValues "colB" in ["A","B"] where "colC is not null" with threshold > 0.9`(colC가 있는 행 중 colB가 A·B인 비율이 0.9 초과), `ColumnLength "colC" > 10 where "colD != Concat(colE, colF)"`.
- **설계 패턴**(해석):
  1. **조건부 필수**: `IsComplete "tax_id" where "country = 'KR'"` — 한국 행만 필수.
  2. **상태별 규칙**: `ColumnValues "refund_amount" > 0 where "status = 'REFUNDED'"`.
  3. **세그먼트 품질**: 지역·고객군별로 규칙을 따로 두어 분모를 분리.
- **분모 이해**: where로 좁힌 규칙의 비율 규칙(Completeness 등)은 걸러진 행을 분모에서 제외하고 계산하는 것이 일반적인 의미이지만, 이 글에서 문서로 확인한 것은 아니다(해석). 확실히 하려면 작은 데이터로 시험한다.
- **행 단위 결과**: 행 단위 식별을 켜면 걸러진 행은 기본 Passed, 옵션으로 SKIPPED. → [where로 걸러진 행의 라벨](#where-filtered-row-label)
- **주의**: where 안의 SparkSQL이 틀리면 규칙 평가 실패. NULL 처리(`is not null`)를 명시한다. 지원 환경은 Glue 4.0뿐이다. → [Glue 4.0 where 지원](#glue-4-where-support)
- **복합 규칙과의 조합**: `(IsComplete "a" where "x=1") and (...)`처럼 where가 붙은 규칙을 괄호로 묶는 형태가 허용되는지는 문서 예에 없어 확인하지 못했다(미확인).

## 그림으로 보기
```mermaid
flowchart LR
    D["전체 행"] --> W["where 조건으로 대상 선택"] --> R["규칙 평가"] --> O["결과"]
```

```mermaid
flowchart TB
    P["규칙"] --> A["국가=KR → tax_id 필수"]
    P --> B["상태=환불 → 환불금액 > 0"]
```

## 예시
- 국가별 필수 필드가 다른 주소 테이블.
- 신규 가입 채널이 'app'인 행에만 기기 ID 필수.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 조건부 규칙 | where로 범위를 좁힘 |
| 복합 규칙 | 여러 규칙을 and·or로 결합 |
| 별도 테이블 분리 | 데이터 자체를 나눔 |
| 전역 규칙 | 모든 행에 적용 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — where 예시
