# 만료·실패 요청 재제출

> 배치 API는 24시간 안에 처리가 끝나지 않으면 남은 요청이 **expired**로 끝난다. 실패(errored)·만료(expired) 요청은 과금되지 않으므로, 결과에서 이들만 골라 **새 배치로 다시 제출**하면 된다.

## 쉽게 말하면
우체국에서 한꺼번에 맡긴 편지 중 배달에 실패한 것만 반송함에서 골라 다시 부치는 것과 같다. 성공한 편지를 다시 보낼 필요는 없다.

## 자세히
(Anthropic "Batch processing" 문서를 2026-12-14에 읽었다.)
- **수명(문서)**: 대부분 1시간 안에 끝나지만, 24시간 안에 처리가 끝나지 않으면 배치가 만료된다. 결과는 생성 후 **29일** 동안 내려받을 수 있다. 수요가 많거나 요청량이 크면 만료가 늘 수 있다.
- **네 가지 결과 유형(문서)**
  | 유형 | 의미 | 과금 |
  |---|---|---|
  | succeeded | 성공, 메시지 결과 포함 | 과금 |
  | errored | 잘못된 요청·서버 오류로 메시지 미생성 | 과금 안 함 |
  | canceled | 모델에 보내기 전에 사용자가 취소 | 과금 안 함 |
  | expired | 24시간이 지나 모델에 못 보냄 | 과금 안 함 |
- **재제출 절차(이 지도의 정리)**
  1. 결과 jsonl을 스트리밍으로 읽으며 `custom_id`별로 유형을 기록한다.
  2. `errored`는 원인 확인: **invalid_request**(요청 형식 오류)는 고쳐서 다시, **서버 오류**는 그대로 다시 제출. `expired`와 `canceled`는 그대로 재제출.
  3. 실패한 `custom_id`만 모아 새 배치를 만든다(같은 ID를 써도 되고, 재시도 번호를 붙여 `...__retry1`로 구분해도 된다).
  4. 재시도 횟수 상한(예: 3회)과 최종 실패 목록 보관.
- **사전 예방(문서의 모범 사례)**: 매우 큰 데이터는 여러 배치로 나눠 관리를 쉽게 하고, **요청 한 건의 형태를 Messages API로 먼저 시험**해 검증 오류를 줄인다. 배치 크기는 100,000건 또는 256MB를 넘지 않게 한다(넘으면 413 오류).
- **참고**: 거절(refusal) 요청은 서버 측 fallback이 배치에 적용되지 않으므로 문서의 "Refusals in Message Batches" 방법으로 따로 재시도한다.

## 그림으로 보기
```mermaid
flowchart TD
  B["배치 결과"] --> S{"유형"}
  S -- "succeeded" --> OK["저장"]
  S -- "errored (형식 오류)" --> FX["요청 고치기"]
  S -- "errored (서버)·expired·canceled" --> RT["그대로 재제출"]
  FX --> NB["새 배치"]
  RT --> NB
  NB --> B
```
```mermaid
flowchart LR
  T0["제출"] --> T1["대부분 1시간 내"] --> T2["24시간 한도"] --> T3["만료"] --> T4["29일 후 결과 다운로드 불가"]
```

## 예시
```python
retry_ids = []
for r in client.messages.batches.results(batch_id):
    if r.result.type in ("errored", "expired", "canceled"):
        retry_ids.append(r.custom_id)
# retry_ids에 해당하는 요청만 다시 모아 새 배치로 제출
```
- 업무: 평가 5,000건 중 87건이 만료 → 그 87건만 다시 제출해 비용 낭비를 막는다.
- 교육 소재: "실패는 과금되지 않는다"는 점이 대량 작업의 부담을 줄이는 방식임을 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| errored | 요청 자체나 서버 문제로 실패 |
| expired | 24시간 내 처리 못 해 못 보냄 |
| canceled | 사용자가 취소 |
| 결과 보관 29일 | 만료와 별개로 결과를 내려받는 기한 |

## 더 읽을거리
- [Batch processing (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/batch-processing) — 결과 유형, 24시간 만료, 29일 보관(직접 읽음).
