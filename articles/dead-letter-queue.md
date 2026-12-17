# 데드 레터 큐

> 여러 번 재시도해도 처리되지 못한 메시지(요청)를 **본 대기열 밖의 별도 큐로 옮겨 따로 보관**하는 장치. 실패한 건이 뒤의 정상 건을 막지 않게 하고, 나중에 원인을 보고 다시 처리할 수 있게 한다.

## 쉽게 말하면
우체국에서 주소 불명 편지가 나오면 계속 같은 편지로 창구를 막는 대신 "반송 보관함"에 따로 넣어 둔다. 그래야 다른 편지는 계속 배달되고, 직원은 나중에 보관함을 열어 왜 못 갔는지 살펴본다. 데드 레터 큐(DLQ)가 그 보관함이다.

## 자세히
(Amazon SQS 개발자 가이드, 직접 읽음)
- **동작**: 소비자가 메시지를 받았지만 삭제(처리 완료)하지 못한 횟수가 `maxReceiveCount`를 넘으면 DLQ로 옮긴다. 이 값을 정하는 설정이 **redrive policy**.
- **maxReceiveCount**: 너무 낮게(예: 1) 잡으면 한 번 실패로 바로 DLQ행이다. 일시 오류에 버틸 만큼 충분한 재시도를 허용해야 한다.
- **같은 계정·같은 리전**에 있어야 하고, DLQ는 먼저 만들어 둔 큐여야 한다. **redrive allow policy**로 어떤 원본 큐가 쓸 수 있는지 제한(특정 큐는 최대 10개 지정, `denyAll` 가능).
- **보존 기간 함정**: 표준 큐는 메시지가 옮겨져도 최초 enqueue 시각이 그대로다. 원본에서 1일 보낸 메시지가 보존 4일짜리 DLQ에 가면 3일 뒤 삭제된다. 그래서 **DLQ 보존 기간을 원본보다 길게** 두라고 권한다.
- **FIFO 주의**: 순서가 중요한 작업(영상 편집 목록 등)에는 DLQ를 쓰지 말라고 문서가 경고한다 — 실패 건이 빠지면 순서가 깨진다.
- **활용**: DLQ의 메시지를 분석하고, 예외 로그를 확인하고, 소비자 처리 시간이 충분했는지 점검한 뒤 **redrive**(DLQ → 원본 큐로 되돌리기)로 재처리. DLQ에 메시지가 들어오면 CloudWatch 알람을 걸어 둔다.
- **LLM 파이프라인 해석**: 모델 호출이 형식 오류·시간 초과로 계속 실패하는 요청을 DLQ에 쌓고, 프롬프트·스키마를 고친 뒤 재투입한다. 이때 [재시도 정책](#retry-policy)의 상한과 [멱등성](#idempotency)이 전제다.

## 그림으로 보기
```mermaid
flowchart LR
    P["요청 발행"] --> Q["본 대기열"]
    Q --> W["작업자"]
    W -->|"성공"| D["삭제 완료"]
    W -->|"실패"| Q
    Q -->|"maxReceiveCount 초과"| L["데드 레터 큐"]
    L --> H["원인 분석·알람"]
    H -->|"수정 후 redrive"| Q
```
```mermaid
sequenceDiagram
    participant Q as 본 큐
    participant W as 작업자
    participant L as DLQ
    Q->>W: 메시지 (1회차)
    W--xQ: 실패
    Q->>W: 메시지 (2회차)
    W--xQ: 실패
    Q->>W: 메시지 (3회차)
    W--xQ: 실패
    Q->>L: 한도 초과, 이동
```

## 예시
- 문서 1,000건을 LLM으로 요약하는 배치에서 3건이 계속 JSON 파싱에 실패한다. 3회 재시도 후 DLQ로 보내면 나머지 997건은 막힘 없이 끝난다. 아침에 DLQ 3건을 열어 보니 입력이 비어 있었다 → 입력 검증 추가 후 redrive.
- 설정 예(SQS redrive policy): `{"deadLetterTargetArn":"<DLQ ARN>","maxReceiveCount":"5"}`

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [재시도 정책](#retry-policy) | 같은 요청을 다시 시도하는 규칙. DLQ는 재시도가 끝난 뒤의 종착지 |
| [우아한 저하](#graceful-degradation) | 장애 중에도 줄어든 기능을 제공. DLQ는 실패 건을 격리 보관 |
| [서킷 브레이커](#circuit-breaker) | 의존 대상이 망가졌을 때 호출 자체를 차단. DLQ는 개별 건 단위 |
| [멱등성](#idempotency) | 재처리해도 결과가 같게 하는 성질. redrive의 안전장치 |

## 더 읽을거리
- [Using dead-letter queues in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) — redrive policy, 보존 기간, FIFO 주의(직접 읽음).
