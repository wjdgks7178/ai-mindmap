# 접근 보고서와 감사 기록

> gated dataset의 작성자는 **접근 요청 전체를 JSON 보고서로 내려받아** 누가 언제 요청·승인됐는지 감사 기록으로 쓸 수 있다.

## 쉽게 말하면
방문자 명부를 내려받아 누가 언제 들어왔는지 점검하는 것이다.

## 자세히
(Hugging Face 문서 직접 확인.)
- "download user access report" 버튼으로 JSON을 받는다.
- 필드: `requestId`, `user`, `fullname`, `status`(pending·accepted·rejected·reset), `email`, `time`(최초 요청 시각), `reviewedAt`(승인·거절 시각, pending은 없음).
- `user`·`fullname`·`email`은 수집을 켠 경우에만 있다. 요청은 항상 `requestId`로 식별한다.
- 작성자는 받은 PII를 직접 처리하고 개인정보 처리 방침 등으로 공개할 책임이 있다. 수집 항목은 새 요청에만 적용되고 기존 요청은 그대로다.
- 감사 용도: 승인 근거를 `extra_gated_fields` 응답과 함께 보관하고 주기적으로 검토.

## 그림으로 보기
```mermaid
flowchart LR
  R["요청"] --> J["JSON 보고서"]
  J --> A["정기 감사"]
  A --> P["부적절 접근 회수"]
```

## 예시
분기마다 보고서를 내려받아 승인 후 오래 쓰지 않은 사용자와 목적이 모호한 응답을 점검.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 접근 보고서 | 요청·승인 이력 |
| 사용 로그 | 실제 사용 행위 기록(별도) |

## 더 읽을거리
- [Hugging Face Hub: Gated datasets](https://huggingface.co/docs/hub/datasets-gated) — 직접 읽음.
