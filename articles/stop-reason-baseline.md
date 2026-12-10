# 종료 사유 기준선

> 응답의 `stop_reason` 분포(end_turn, max_tokens, tool_use, refusal 등)를 **평소 비율로 기록해 두고**, 프롬프트·모델 변경 뒤 달라졌는지 비교하는 기준선.

## 쉽게 말하면
평소 체온을 알아야 열이 났는지 안다. 종료 사유 비율의 평소 값이 기준선이다.

## 자세히
(Claude 문서의 stop_reason 값 정의를 근거로 한 운영 원칙이다.)
- 값: `end_turn`, `max_tokens`, `stop_sequence`, `tool_use`, `pause_turn`, `refusal`, `model_context_window_exceeded`([값 표](#stop-reason-table)).
- 기준선: 서비스별·모델별·프롬프트 버전별로 일주일 정도의 분포를 저장한다.
- 비교: 변경 후 `max_tokens` 비율이 늘면 출력 잘림, `refusal`이 늘면 정책 거절 증가([거절 비율](#refusal-rate-monitoring)).
- 오류(HTTP 4xx/5xx)와 stop reason은 다르게 집계한다.

## 그림으로 보기
```mermaid
flowchart LR
  P["평소 분포 기준선"] --> C["변경 후 분포 비교"]
  C --> D["급변하면 원인 조사"]
```

## 예시
프롬프트를 바꾼 날 max_tokens 비율이 1%에서 8%로 뛰면 출력 한도를 점검.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기준선 | 평소 분포 |
| 알림 | 기준선 이탈 |

## 더 읽을거리
- [Claude Docs: Handling stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 2026-12-10 기준 앞부분 직접 읽음.
