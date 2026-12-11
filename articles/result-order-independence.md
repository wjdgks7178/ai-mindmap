# 결과 순서 비의존 설계

> 비동기 처리 결과가 **요청한 순서대로 돌아온다고 가정하지 않고**, 각 결과에 붙은 고유 키(예: `custom_id`)로 원본과 결합하는 설계 원칙.

## 쉽게 말하면
식당에서 주문한 순서대로 음식이 나오리라 기대하지 않고, 각 접시에 붙은 테이블 번호표를 보고 서빙한다. 빨리 되는 요리가 먼저 나오기 때문에 순서는 믿을 수 없다.

## 자세히
(Claude Message Batches 공식 문서 기준)
- **문서의 경고**: "배치 결과는 **어떤 순서로든** 반환될 수 있고 배치를 만들 때의 요청 순서와 일치하지 않을 수 있다." 문서의 예에서는 두 번째 요청의 결과가 첫 번째보다 먼저 돌아온다. **요청과 결과를 정확히 맞추려면 항상 `custom_id` 필드를 사용하라.**
- **이유**: 높은 처리량과 동시 처리 때문에 완료 순서가 요청 순서와 무관하다. 대부분 1시간 안에 끝나지만, 24시간까지 걸리거나 만료될 수 있다.
- **설계 원칙**:
  1. **키로 결합**: `custom_id → 원본 레코드` 맵을 만들어 결과를 합친다([작명 규칙](#custom-id-naming-scheme)).
  2. **순서 가정 금지**: 결과 리스트의 인덱스로 원본을 찾지 않는다(`results[i]` ↔ `requests[i]` 금지).
  3. **멱등 저장**: 같은 `custom_id`의 결과가 두 번 들어와도 덮어쓰기로 안전(upsert).
  4. **부분 완료 허용**: 일부만 돌아와도 처리 가능하게 하고, 빠진 키를 목록으로 파악([부분 재시도](#partial-batch-retry)).
  5. **스트리밍 처리**: 결과 JSONL을 한 줄씩 읽어 즉시 저장(전체를 메모리에 올려 정렬하지 않는다).
- **일반 확장**: 메시지 큐, 분산 작업(워커 병렬), 비동기 API, 웹훅 모두 순서를 보장하지 않는 경우가 많아 같은 원칙이 적용된다.
- **검증**: 제출한 `custom_id` 집합과 받은 집합을 비교해 누락·중복을 확인.

## 그림으로 보기
```mermaid
flowchart LR
    R1["요청 A"] --> B["배치"]
    R2["요청 B"] --> B
    R3["요청 C"] --> B
    B --> O["결과 순서: C, A, B"]
    O --> M["custom_id로 결합"]
    M --> S["원본 A, B, C에 올바르게 저장"]
```

## 예시
```python
originals = {make_id("summ", d.id): d for d in docs}
for r in client.messages.batches.results(batch_id):
    doc = originals[r.custom_id]            # 순서가 아니라 키로 찾기
    if r.result.type == "succeeded":
        doc.summary = r.result.message.content[0].text
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 순서 비의존 | 키로 결합, 인덱스 가정 금지 |
| 순서 보장 큐 | FIFO 같은 구조(배치 API는 해당 안 됨) |
| 멱등성 | 같은 결과를 두 번 처리해도 안전 |
| [custom_id 작명](#custom-id-naming-scheme) | 키를 어떻게 짓는가 |

## 더 읽을거리
- [Claude Docs: Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) — 결과 순서 경고(열어서 읽음)
