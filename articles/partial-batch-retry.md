# 배치 부분 재시도

> 배치 결과에서 **`errored`·`expired`·`canceled`인 요청만 골라** 새 배치로 다시 제출하는 방법. 성공한 요청은 건드리지 않는다.

## 쉽게 말하면
시험지 1만 장을 채점 맡겼는데 300장이 못 돌아왔다면 전체를 다시 맡기지 않고 못 받은 300장만 다시 맡긴다. 어느 장인지 알려면 이름표(`custom_id`)가 있어야 한다.

## 자세히
(Claude Message Batches 공식 문서 기준)
- **결과 유형 4가지**: `succeeded`(성공, 메시지 포함), `errored`(오류, 메시지 없음 — 잘못된 요청·내부 서버 오류 등, **과금 안 됨**), `canceled`(전송 전에 사용자가 취소, **과금 안 됨**), `expired`(24시간 만료 전 처리되지 못함, **과금 안 됨**).
- **만료**: 배치는 24시간 안에 끝나지 않으면 만료된다. 수요에 따라 처리가 느려져 만료되는 요청이 늘 수 있다. 결과는 생성 후 **29일** 동안 내려받을 수 있다.
- **집계**: `request_counts`가 처리 중인 수와 유형별 수를 센다. `processing_status`는 `in_progress` → `ended`.
- **재시도 절차(제안)**:
  1. `results_url`의 JSONL을 **스트리밍**으로 읽는다(결과가 클 수 있어 한꺼번에 내려받지 말라고 문서 권고).
  2. `custom_id`별로 상태를 저장(성공은 결과 저장)
  3. `expired`는 그대로 재제출, `canceled`도 의도에 따라 재제출
  4. `errored`는 **원인 확인**: 잘못된 요청(예: 파라미터·크기 오류)은 수정 후 재제출, 서버 오류는 그대로 재제출
  5. 재제출용 새 배치를 만들되 **같은 `custom_id`**를 유지하거나 재시도 차수 접두어(`r2-…`)를 붙여 추적([작명 규칙](#custom-id-naming-scheme))
  6. 재시도 횟수 상한을 두고 초과분은 사람 검토
- **거절(refusal)**: 서버 측 폴백은 배치에 적용되지 않으며, 거절된 요청의 재시도는 별도 절차를 따른다(문서가 별도 문서로 안내).
- **주의**: 성공 결과를 다시 보내면 중복 과금. 재제출 전에 원본 결과 저장소에서 성공 건을 제외한다.

## 그림으로 보기
```mermaid
flowchart TB
    R["배치 결과 JSONL 스트림"] --> S{"result.type"}
    S -->|succeeded| OK["저장"]
    S -->|errored| E{"원인?"}
    S -->|expired / canceled| Q["재제출 대기열"]
    E -->|요청 오류| F["수정"] --> Q
    E -->|서버 오류| Q
    Q --> N["새 배치로 제출(한도 내)"]
```

## 예시
```python
retry = []
for r in client.messages.batches.results(batch_id):
    if r.result.type == "succeeded":
        save(r.custom_id, r.result.message)
    elif r.result.type in ("expired", "canceled", "errored"):
        retry.append(r.custom_id)
resubmit(retry)    # 원본 요청 정의에서 해당 custom_id만 골라 새 배치로
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 부분 재시도 | 실패한 요청만 새 배치로 |
| 전체 재실행 | 성공 건까지 중복 과금 |
| [지터 백오프](#full-jitter) | 개별 API 호출의 재시도(배치와 별개) |
| [배치 만료](#batch-expiration) | 재시도가 필요해지는 원인 중 하나 |

## 더 읽을거리
- [Claude Docs: Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) — 결과 유형·만료·결과 스트리밍(열어서 읽음)
