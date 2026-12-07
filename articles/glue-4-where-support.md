# Glue 4.0 where 지원

> DQDL의 `where` 절이 AWS Glue 4.0에서만 지원된다는 제약. 다른 Glue 버전에서는 이 문법을 쓸 수 없다.

## 쉽게 말하면
최신 스마트폰에서만 되는 기능이 있듯, `where` 조건부 규칙도 특정 버전(Glue 4.0)에서만 작동한다. 오래된 작업 환경에 이 규칙을 넣으면 의도대로 돌지 않을 수 있다.

## 자세히
(AWS Glue 개발자 가이드 「DQDL reference」 Filtering with Where Clause 절, 2026-12-07 열람. 실행하지 않음.)
- **문서의 명시**: "Where Clause is only supported in AWS Glue 4.0."
- **함께 있는 제한**(같은 문서): 동적 규칙(`last()`)은 AWS Glue ETL에서만 지원되고 Data Catalog 기반 품질 검사에서는 지원되지 않는다. Analyzers도 Data Catalog에서는 미지원. 레이블도 Glue ETL에서만 사용 가능. 즉 DQDL 기능마다 쓸 수 있는 환경이 다르다.
- **확인 순서**(제안): ① 작업의 Glue 버전 확인, ② 쓰려는 기능(where·동적 규칙·레이블·분석기)이 그 환경에서 지원되는지 문서 표로 확인, ③ 작은 규칙셋으로 먼저 시험.
- **버전 변화**(해석): 이 문서는 시점이 지나면 바뀔 수 있다. 문서에서 "4.0에서만"이라고 한 것이 이후 버전에서 어떻게 되는지는 이 글에서 확인하지 못했으므로, 5.x 이상 사용 시 최신 문서를 확인해야 한다.
- **where 구문**: `<DQDL 규칙> where "<SparkSQL 조건>"`. 유효하지 않은 SparkSQL이면 `IllegalArgumentException`. → [where로 걸러진 행의 라벨](#where-filtered-row-label)

## 그림으로 보기
```mermaid
flowchart LR
    G["Glue 버전"] --> C{"4.0?"}
    C -->|예| W["where 사용 가능"]
    C -->|아니오| X["문서 확인 필요"]
```

```mermaid
flowchart TB
    F["DQDL 기능"] --> A["where: Glue 4.0"]
    F --> B["동적 규칙·레이블·Analyzers: Glue ETL"]
```

## 예시
- 새 규칙셋 배포 전 `Glue version` 필드가 4.0인지 점검 체크리스트에 추가.
- 팀 위키에 "기능별 지원 환경 표"를 만들어 문서 변경 때 갱신.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Glue 버전 제약 | 런타임 버전에 따른 기능 지원 |
| Glue ETL 제약 | 작업 유형(ETL vs Data Catalog)에 따른 지원 |
| SparkSQL 문법 | where 조건 안에 쓰는 SQL |
| [조건부 규칙 설계](#conditional-rule-design) | where를 쓰는 방법 |

## 더 읽을거리
- [AWS Glue DQDL 레퍼런스](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — Where Clause·지원 환경 메모
