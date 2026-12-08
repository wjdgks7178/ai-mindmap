# 통계 제외 감사 기록

> 동적 규칙의 기준선에서 통계를 제외할 때 "누가·언제·왜·무엇을" 남기는 기록. 제외는 기준선을 바꿔 이후 판정에 영향을 주므로 흔적 없이 하면 나중에 설명이 안 된다.

## 쉽게 말하면
회계 장부에서 한 줄을 지울 땐 지운 줄을 줄로 긋고 서명과 날짜를 적는다. 말없이 지우면 훗날 돈이 왜 안 맞는지 아무도 모른다. 기준선에서 데이터를 빼는 일도 똑같다.

## 자세히
(AWS Glue 문서 「DQDL reference」의 통계 제외 절과 「Logging AWS Glue API calls with AWS CloudTrail」을 직접 확인. 제외 조작이 CloudTrail에 어떤 이벤트명으로 남는지는 확인하지 못했다.)
- **무엇이 문제인가**: Glue 콘솔의 Data Quality 탭에서 통계를 골라 "Exclude Statistics"를 누르면 이후 동적 규칙 계산에서 빠진다. 콘솔 클릭 한 번으로 판정 기준이 바뀌지만, 문서는 사유를 남기는 칸을 설명하지 않는다.
- **자동으로 남는 것**: CloudTrail은 Glue 콘솔·코드의 API 호출을 이벤트로 기록해 누가·언제·어느 IP에서 요청했는지 알려 준다. 트레일을 만들지 않으면 Event history에서 최근 이벤트만 본다(문서). 따라서 "누가 언제"는 상당 부분 자동이지만 **"왜"는 사람이 적어야** 한다.
- **직접 남길 최소 필드(제안)**: `일시`, `담당자`, `데이터셋·규칙`, `제외한 통계(날짜·값)`, `사유(백필·장애·마이그레이션)`, `티켓 링크`, `해제 예정일`. 위치는 규칙 저장소의 CHANGELOG나 티켓.
- **검토 규칙(제안)**: 제외가 월 N회를 넘으면 규칙·창 크기 설계 문제로 본다. 제외 사유가 "원인 불명"이면 제외 대신 조사한다.
- **가드레일**: 제외 권한을 가진 역할을 제한하고, 제외 후 첫 실행 결과를 리뷰어가 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
    E["이상 통계 발견"] --> T["티켓 작성: 사유·범위"]
    T --> X["콘솔에서 통계 제외"]
    X --> C["CloudTrail: 누가·언제 자동 기록"]
    X --> L["변경 로그에 사유 기록"]
    L --> R["월간 제외 횟수 검토"]
```

```mermaid
sequenceDiagram
    participant D as 담당자
    participant G as Glue 콘솔
    participant T as CloudTrail
    participant W as 변경 로그
    D->>G: 통계 제외
    G->>T: API 호출 기록
    D->>W: 사유·티켓 기록
```

## 예시
`2026-12-01 | 김OO | orders/RowCount | 11-30 값 5,000,000 제외 | 레거시 백필 | TICKET-482 | 12-08 재검토`

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 통계 제외 | 기준선 계산에서 값을 뺌 |
| 감사 기록 | 제외를 했다는 사실과 이유를 남김 |
| CloudTrail | 행위 로그(누가·언제). 사유는 없음 |
| [기준선 오염](#baseline-contamination) | 제외하려는 이유가 되는 현상 |

## 더 읽을거리
- [Logging AWS Glue API calls with AWS CloudTrail](https://docs.aws.amazon.com/glue/latest/dg/monitor-cloudtrail.html) — Glue 호출이 CloudTrail에 기록되는 방식(직접 확인)
- [DQDL reference](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — 통계 제외 절
