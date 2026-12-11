# 배치 상태 폴링

> 제출한 배치가 끝났는지 **`processing_status`를 주기적으로 조회**해 확인하는 방법. `in_progress` → `ended`가 되면 결과를 내려받는다.

## 쉽게 말하면
세탁소에 맡긴 옷이 다 됐는지 하루에 몇 번 전화로 물어보는 것과 같다. 너무 자주 물으면 번거롭고 너무 드물게 물으면 늦게 찾는다. 알맞은 간격으로 물어보고 끝났다고 하면 찾으러 간다.

## 자세히
(Claude Message Batches 공식 문서 기준)
- **상태 필드**: `processing_status`는 `in_progress`로 시작해 모든 요청의 처리가 끝나고 결과가 준비되면 **`ended`**가 된다. 콘솔에서 보거나 조회(retrieve) 엔드포인트로 확인한다.
- **조회 응답의 주요 필드(문서 예시)**: `id`(예: `msgbatch_…`), `request_counts`(`processing`, `succeeded`, `errored`, `canceled`, `expired`), `created_at`, `expires_at`(생성 시각 + 24시간), `ended_at`, `cancel_initiated_at`, `results_url`(끝나기 전에는 `null`).
- **폴링 루프(문서 방식)**: 배치 `id`(생성 응답이나 목록에서 얻음)로 상태를 주기적으로 조회하다가 `ended`면 멈춘다. 문서의 예는 상태 확인 후 대기하는 반복 구조다.
- **간격(제안)**: 대부분 1시간 안에 끝난다는 문서 설명에 맞춰 처음엔 수 분 간격, 이후 점차 늘려 조회 횟수를 줄인다. 폴링 요청에도 속도 제한이 있다(배치 API HTTP 요청 제한). 지터를 섞으면 여러 작업이 동시에 묻는 것을 피한다([몰림 현상](#thundering-herd)).
- **종료 조건**: `ended` 외에 `expires_at`을 넘겼는지도 확인해 만료 처리. 취소한 경우 `cancel_initiated_at`이 채워진다.
- **끝난 뒤**: `results_url`에서 JSONL을 **스트리밍**으로 읽고, 유형별(`succeeded`·`errored`·`canceled`·`expired`)로 처리한다([부분 재시도](#partial-batch-retry)).
- **대안(일반)**: 폴링 대신 장시간 작업을 상태 저장소·스케줄러에 맡겨 다음 실행에서 상태를 확인하는 패턴(루틴·크론). 작업이 길면 프로세스를 붙잡고 있지 않는 편이 낫다.

## 그림으로 보기
```mermaid
sequenceDiagram
    participant C as 클라이언트
    participant A as Batches API
    C->>A: 배치 생성
    A-->>C: id, in_progress, expires_at
    loop 주기적 조회
        C->>A: retrieve(id)
        A-->>C: processing_status
    end
    A-->>C: ended + results_url
    C->>A: 결과 스트리밍
```

## 예시
```python
import time
while True:
    b = client.messages.batches.retrieve(batch_id)
    if b.processing_status == "ended":
        break
    time.sleep(60)          # 필요하면 간격을 점차 늘린다
for r in client.messages.batches.results(batch_id):
    ...
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 폴링 | 클라이언트가 주기적으로 물음 |
| 웹훅 | 서버가 끝나면 알려 줌(이 문서에서는 폴링 방식을 안내) |
| [배치 만료](#batch-expiration) | 24시간 안에 못 끝나면 만료 |
| request_counts | 처리 중·유형별 건수 |

## 더 읽을거리
- [Claude Docs: Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) — 상태 추적과 폴링 예제(열어서 읽음)
