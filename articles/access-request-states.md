# 접근 요청 상태 모델

> Hugging Face gated datasets의 요청은 **pending·accepted·rejected·reset** 네 상태를 오간다.

## 쉽게 말하면
신청서 서랍이 네 칸이다: 대기, 승인, 거절, 그리고 "처음부터 다시"로 돌려보낸 칸.

## 자세히
(Hugging Face 문서 직접 확인.)
- **pending**: 승인 대기. 수동 승인 모드에서만 채워진다. Accept 또는 Reject 가능.
- **accepted**: 접근 허용. 언제든 Reject할 수 있고, Cancel하면 pending으로 돌아간다.
- **rejected**: 거절됨. 사용자는 다시 요청할 수 없고 "요청이 거절되었다"는 메시지를 본다.
- **reset**: 이전 결정을 철회하고 사용자가 약관에 다시 동의해 새로 요청하게 한다. pending(요청을 큐에 되돌림), rejected(재요청 차단)와 다르다.
- API: `GET /api/datasets/{repo_id}/user-access-request/{status}`, `POST .../handle`(`rejectionReason`·`resetReason` 최대 200자), `POST .../grant`. write 권한 토큰 필요.
- `huggingface_hub`에 `list_pending_access_requests`, `accept_access_request`, `reject_access_request`, `grant_access` 등이 있다.

## 그림으로 보기
```mermaid
stateDiagram-v2
  [*] --> pending
  pending --> accepted: Accept
  pending --> rejected: Reject
  accepted --> pending: Cancel
  accepted --> rejected: Reject
  accepted --> reset: Reset
  reset --> pending: 재요청
```

## 예시
```python
from huggingface_hub import HfApi
api = HfApi()
reqs = api.list_pending_access_requests("org/dataset", repo_type="dataset")
```
(함수명은 문서의 링크에서 확인. 인자 형태는 라이브러리 문서로 재확인.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| pending | 검토 대기 |
| rejected | 재요청 불가 |
| reset | 약관 재동의 후 새 요청 |

## 더 읽을거리
- [Hugging Face Hub: Gated datasets](https://huggingface.co/docs/hub/datasets-gated) — 직접 읽음.
