# 거절 비율 회귀 감시

> 프롬프트·모델·입력 분포를 바꾼 뒤 **`refusal` 비율이 이전보다 늘었는지(회귀) 확인**하는 감시. 거절은 HTTP 200 정상 응답이라 오류율에 안 잡힌다.

## 쉽게 말하면
새 규칙을 적용한 뒤 신청 반려율이 갑자기 오르지 않았는지 보는 것이다.

## 자세히
(Claude 문서 직접 확인.)
- 문서: 거절은 **HTTP 200**의 정상 응답이고 `stop_details`가 정책 범주를 알려 준다. 다른 Claude 모델로 재시도하면 응답을 받는 경우가 많다.
- 회귀 점검: 변경 전후 같은 평가 세트로 `refusal` 비율을 비교한다(일반 원칙).
- 늘었다면 `stop_details` 범주별로 분석하고 프롬프트 표현을 점검한다. `reasoning_extraction` 범주는 모델을 바꾸지 말고 프롬프트를 바꿔야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  B["변경 전 refusal 비율"] --> C["변경 후 비율"]
  C --> D{"유의하게 증가?"}
  D -->|예| A["stop_details 범주별 조사"]
```

## 예시
시스템 프롬프트 개편 후 평가 세트 300건에서 refusal이 0.3%→2.0%로 늘면 롤백 검토.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 거절 비율 | 정책 거절 빈도 |
| 오류율 | HTTP 실패 |

## 더 읽을거리
- [Claude Docs: Handling stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 2026-12-10 기준 앞부분 직접 읽음.
