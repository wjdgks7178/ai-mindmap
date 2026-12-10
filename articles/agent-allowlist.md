# 에이전트 허용 목록

> AI 에이전트가 **호출할 수 있는 도구·API·데이터를 명시적으로 허용한 것에만** 한정하는 방식. OWASP LLM06 "과도한 권한(Excessive Agency)" 위험을 줄인다.

## 쉽게 말하면
신입 직원에게 모든 열쇠를 주지 않고, 필요한 방 열쇠만 목록으로 지급하는 것과 같다.

## 자세히
(OWASP LLM Top 10 2025 목록 페이지에서 LLM06 Excessive Agency를 확인했다. 해당 페이지는 위험을 "LLM 기반 시스템이 어느 정도의 행위 권한을 부여받는다" 수준으로 짧게만 설명한다. 허용 목록 설계는 [기본 거부](#deny-by-default)와 최소 권한 원칙(OWASP 인가 치트시트)을 적용한 일반 원칙이다.)
- 도구는 이름·인자 범위까지 허용 목록으로 정하고 나머지는 거부한다.
- Agent SDK도 `allowedTools`로 자동 승인할 도구를 지정하고 `disallowedTools`는 다른 설정과 무관하게 차단한다(Agent SDK 문서).
- 고위험 동작(삭제·결제)은 사람 승인 단계를 둔다.

## 그림으로 보기
```mermaid
flowchart LR
  A["에이전트 요청"] --> L{"허용 목록에 있나?"}
  L -->|예| X["실행"]
  L -->|아니오| D["거부"]
```

## 예시
읽기 전용 도구 3개만 허용하고 쓰기·삭제는 승인 후에만.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 허용 목록 | 명시한 것만 가능 |
| 차단 목록 | 명시한 것만 불가 |

## 더 읽을거리
- [OWASP GenAI: Top 10 for LLM Applications 2025](https://genai.owasp.org/llm-top-10/) — 목록 페이지 직접 읽음(항목 설명은 요약 수준).
- [OWASP Cheat Sheet: Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) — 직접 읽음.
