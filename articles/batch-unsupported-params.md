# 배치에서 못 쓰는 기능

> Message Batches에는 **스트리밍, Fast mode, 서버 측 폴백, `max_tokens: 0`, 비동기 도구** 같은 일부 파라미터가 지원되지 않는다. 포함하면 검증 오류가 난다.

## 쉽게 말하면
느린 배송(배치)에서는 "실시간 위치 추적(스트리밍)"이나 "특급 처리(Fast mode)" 같은 서비스를 신청할 수 없다. 서비스 성격이 맞지 않기 때문이다. 대부분의 일반 주문은 그대로 되지만 몇 가지 옵션은 빠진다.

## 자세히
(Claude Message Batches 공식 문서 "What can be batched" 기준)
- **배치 가능한 것**: Messages API 요청의 **거의 전부** — 비전, 서버 도구(웹 검색·웹 페치·코드 실행·MCP 커넥터·advisor·도구 검색)를 포함한 도구 사용, 시스템 메시지, 멀티턴 대화, 확장 사고(extended thinking), 대부분의 베타 기능. 요청이 독립 처리되므로 한 배치에 **서로 다른 유형을 섞어도** 된다.
- **미지원 파라미터(검증 오류)**:

| 파라미터 | 이유(문서) |
|---|---|
| `stream: true` | 배치 결과는 스트림이 아니라 **하나의 파일**로 돌아온다 |
| `speed`(Fast mode) | 동기 지연을 줄이는 기능이라 비동기 배치에 해당 없음 |
| `fallbacks`(서버 측 폴백) | 배치에 적용되지 않음. 거절된 요청의 재시도는 별도 절차("Refusals in Message Batches") |
| `max_tokens: 0` | 배치 제한 사항 절 참조 |
| `tool_result`의 `status`와 비동기 도구 | 비동기 도구는 배치 요청에서 사용 불가 |

- **모델**: 모든 활성 모델이 배치를 지원한다.
- **캐시 팁**: 처리에 5분 넘게 걸릴 수 있어 공유 컨텍스트 배치에는 **1시간 캐시 지속시간**을 고려한다.
- **설계 영향**: 스트리밍·즉시 폴백이 필요한 화면 호출은 일반 API로, 대량 분석은 배치로 나눈다([혼합 설계](#hybrid-realtime-batch-design)). 폴백이 필요하면 클라이언트 쪽에서 [재제출](#partial-batch-retry)으로 처리한다.
- 지원 목록은 바뀔 수 있으니 제출 전에 문서의 최신 표를 확인한다.

## 그림으로 보기
```mermaid
flowchart TB
    R["요청 정의"] --> C{"미지원 파라미터 포함?<br/>stream·speed·fallbacks·max_tokens 0·async tool"}
    C -->|예| E["검증 오류"]
    C -->|아니오| OK["배치 접수"]
```

## 예시
- 안 됨: `{"stream": true, ...}` → 오류. 결과는 `.jsonl` 파일로 받는다.
- 됨: 도구 사용 + 확장 사고 + 시스템 메시지가 있는 요청, 다른 모델을 섞은 요청.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 배치 미지원 항목 | stream·Fast mode·서버 폴백 등 |
| 배치 가능 항목 | 대부분의 Messages 기능 |
| [실시간 API](#batch-vs-realtime-tradeoff) | 스트리밍·즉시 응답 |
| [배치 재시도](#partial-batch-retry) | 서버 폴백 대신 쓰는 방법 |

## 더 읽을거리
- [Claude Docs: Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) — 지원·미지원 목록(열어서 읽음)
