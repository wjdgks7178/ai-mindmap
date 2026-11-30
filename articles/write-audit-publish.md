# Write-Audit-Publish

> 데이터를 **① 임시 공간에 쓰고(Write) ② 검증하고(Audit) ③ 통과한 것만 운영에 반영(Publish)** 하는 데이터 파이프라인 패턴이다. 소비자(대시보드·모델 학습)는 검증을 통과한 데이터만 보게 된다. lakeFS에서는 브랜치와 병합 전 훅(pre-merge hook)으로, Iceberg에서는 브랜치와 fast-forward로 구현한다.

## 쉽게 말하면
신문사가 기사를 바로 지면에 싣지 않고 교정 책상(임시 공간)에서 오탈자·사실 확인을 거쳐 통과한 기사만 인쇄한다. 틀린 기사는 교정 책상에서 버리면 독자는 틀린 기사를 본 적이 없다.

## 자세히
확인한 출처: lakeFS 훅 블로그(직접 읽음). Iceberg 방식은 검색 결과 요약만 확인했고 AWS 글 본문은 열지 못했다.
- **3단계**
  1. **Write**: 새 데이터를 운영(main)이 아닌 **브랜치**에 쓴다.
  2. **Audit**: 그 브랜치에 데이터 품질·스키마·형식 검사를 돌린다.
  3. **Publish**: 통과하면 main에 병합(또는 fast-forward). 실패하면 브랜치를 버린다. main은 실패한 배치를 본 적이 없다.
- **lakeFS 구현**
  - lakeFS는 **pre-commit**과 **pre-merge** 이벤트를 지원하고 훅이 실패하면 해당 동작이 막힌다. pre-merge 훅이 감사 관문이며, 보호 브랜치에 있는 데이터는 "통과를 거쳤다"는 보장을 가진다.
  - 훅은 HTTP POST로 저장소·브랜치 정보가 담긴 JSON을 받고, **2xx 응답이면 진행, 그 외 상태 코드면 실패**로 처리한다(블로그 설명).
  - 설정은 `_lakefs_hooks/` 아래 YAML에 둔다. 블로그의 예(요약): 이름 `NoCSVInMainBranch`, `on: pre-merge`, 대상 브랜치 `main`, 훅 `type: webhook`, 웹훅이 병합 diff를 스캔해 추가된 `.csv`가 있으면 오류를 반환해 병합을 거부.
  - 블로그가 소개한 검사: 메타데이터 검증(새 테이블을 메타스토어에 등록), 재현성(커밋 메타데이터에 Git 해시 요구), 스키마 강제(PII 컬럼명 차단), 통계 기반 품질 검사, 형식 강제(컬럼형 포맷), 파티션 완전성·중복 탐지. 오픈소스 `lakeFS-hooks`에는 형식·간단한 스키마 검사(pre-merge)와 파티션 불변성·커밋 메타데이터(pre-commit) 예제가 있다.
- **Iceberg 구현(검색 요약, 본문 미확인)**: 작성자는 브랜치에 쓰고 검사 후 main을 브랜치 스냅샷으로 fast-forward한다. 메타데이터 연산이라 Parquet 파일은 한 번만 쓰이고, 실패한 배치는 브랜치를 삭제해 폐기한다.
- **다른 방식과의 차이(제안)**: 그냥 main에 쓰고 사후 검증하면 소비자가 불량 데이터를 먼저 볼 수 있다. WAP는 사전 관문이다.
- **한계(제안)**: 검증 규칙이 부실하면 "통과했으니 안전"이라는 잘못된 안심을 준다. 큰 배치의 감사 시간이 파이프라인 지연이 된다. 검증 실패 시 알림·재처리 절차가 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
  W["Write: 브랜치에 쓰기"] --> A["Audit: 품질·스키마·형식 검사"]
  A --> Q{"통과?"}
  Q -->|"예"| P["Publish: main에 병합"]
  Q -->|"아니오"| X["브랜치 폐기·알림"]
```
```mermaid
sequenceDiagram
  participant E as ETL
  participant B as 브랜치
  participant H as pre-merge 훅
  participant M as main
  E->>B: 새 데이터 커밋
  B->>H: 병합 시도
  H-->>B: 2xx(통과) / 그 외(실패)
  B->>M: 통과 시에만 병합
```

## 예시
```yaml
# _lakefs_hooks/ 의 YAML (블로그 예 요약)
name: NoCSVInMainBranch
on:
  pre-merge:
    branches: [main]
hooks:
  - id: csv_diff_webhook
    type: webhook
    properties:
      url: "http://<host:port>/webhooks/csv"
```
- 교육 활용: 틀린 데이터를 일부러 브랜치에 넣고 검증이 병합을 막는 과정을 단계별 그림으로 그려 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Write-Audit-Publish | 검증 통과 후에만 운영 반영(사전 관문) |
| 사후 모니터링 | 이미 반영된 뒤 이상을 탐지 |
| pre-commit 훅 | 커밋 직전 검사 |
| pre-merge 훅 | 병합 직전 검사, 운영 반영 관문 |
| [lakeFS 데이터 버전 관리](#lakefs-data-versioning) | 브랜치·커밋으로 데이터를 관리하는 기반 |

## 더 읽을거리
- [Implementing lakeFS Hooks for Write-Audit-Publish for Data](https://lakefs.io/blog/lakefs-hooks/) — pre-merge 훅과 YAML 예(직접 읽음).
- [Iceberg 브랜치로 WAP 구현 (AWS 블로그)](https://aws.amazon.com/blogs/big-data/build-write-audit-publish-pattern-with-apache-iceberg-branching-and-aws-glue-data-quality/) — 검색 결과로만 확인, 본문 미열람.
