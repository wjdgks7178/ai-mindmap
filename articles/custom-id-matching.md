# custom_id 매칭

> 배치 API에서 **`custom_id`는 요청마다 붙이는 고유 이름표**다. 결과가 요청 순서대로 오지 않으므로, 결과를 원래 요청과 짝지으려면 반드시 이 값으로 매칭해야 한다.

## 쉽게 말하면
식당에서 여러 주문을 한꺼번에 넣었는데 음식이 나오는 순서가 제각각이다. 주문서마다 테이블 번호표가 붙어 있어야 어느 요리가 어느 손님 것인지 안다. `custom_id`가 그 번호표다.

## 자세히
(Anthropic Message Batches API 문서 직접 확인, 2026-12-10.)
- **형식**: 요청 하나는 `custom_id`와 표준 Messages API 파라미터 `params`로 구성된다. `custom_id`는 **배치 안에서 고유**해야 하고 1~64자, 영문·숫자·하이픈·밑줄만 가능하다(`^[a-zA-Z0-9_-]{1,64}$`).
- **결과 순서 비보장**: 배치 결과는 **어떤 순서로도 반환될 수 있고** 요청 순서와 다를 수 있다. 문서 예시에서도 두 번째 요청의 결과가 먼저 온다. 올바른 매칭은 항상 `custom_id`로 한다.
- **권장 사항**: 사람이 알아보는 **의미 있는 값**을 쓴다(예: `invoice-2026-12-0042`, `doc-8841-chunk-3`). 중복이 있으면 문제 해결 목록의 "각 요청의 custom_id가 고유한가"에 걸린다.
- **결과 처리**: 결과는 `.jsonl`(줄마다 JSON 객체)이며 각 줄에 `custom_id`와 `result.type`(`succeeded`·`errored`·`canceled`·`expired`)이 있다. 오류가 `invalid_request_error`면 요청 본문을 고쳐야 하고, 서버 오류면 그대로 재시도할 수 있다. 한 요청의 실패가 다른 요청 처리에는 영향을 주지 않는다.
- **설계 팁(일반 원칙)**: 원본 데이터의 기본키를 id에 넣어 두면 재제출·부분 재시도·결과 병합이 쉽다. 64자 제한 때문에 긴 키는 해시 또는 짧은 접두어로 줄이고 별도 매핑표를 보관한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["요청 A<br/>custom_id=doc-1"] --> B["배치 처리"]
  C["요청 B<br/>custom_id=doc-2"] --> B
  B --> R2["결과 doc-2 먼저"]
  B --> R1["결과 doc-1 나중"]
  R1 --> M["custom_id로 매칭"]
  R2 --> M
```
```mermaid
sequenceDiagram
  participant U as 사용자 코드
  participant API as Batches API
  U->>API: 요청 목록 제출 (각각 custom_id)
  API-->>U: 처리 완료
  U->>API: results 요청 (jsonl)
  API-->>U: 순서 무관한 결과 줄들
  U->>U: custom_id → 원본 레코드 매핑
```

## 예시
```python
requests = [Request(custom_id=f"review-{r.id}", params=...) for r in reviews]
...
by_id = {r.id: r for r in reviews}
for res in client.messages.batches.results(batch.id):
    rec = by_id[res.custom_id.removeprefix("review-")]
    if res.result.type == "succeeded": save(rec, res.result.message)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| custom_id | 요청-결과 짝짓기용, 내가 정함 |
| 배치 id(`msgbatch_...`) | 배치 전체의 식별자, API가 정함 |
| 요청 순서 | 결과 순서와 무관, 의존하면 안 됨 |
| [JSONL](#jsonl-format) | 결과 파일 형식 |

## 더 읽을거리
- [Batch processing (Anthropic)](https://docs.anthropic.com/en/docs/build-with-claude/batch-processing) — custom_id 규칙·결과 순서·오류 유형, 직접 읽음.
