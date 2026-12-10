# 위험 기반 MFA

> **위험 신호가 있을 때만 MFA나 추가 인증**을 요구해 보안과 편의를 맞추는 방식. MFA를 가장 강력한 통제로 본다.

## 쉽게 말하면
평소 다니던 문은 그냥 통과하고, 낯선 시간·낯선 기기로 오면 신분증을 한 번 더 확인하는 경비와 같다.

## 자세히
(OWASP 방어 치트시트 직접 확인.)
- MFA는 가장 강력한 통제로, 문서는 마이크로소프트 분석을 인용해 **계정 침해의 99.9%를 막았을 것**이라고 한다.
- 위험 신호 예: 새 기기·IP, 낯선 위치, 차단 목록이나 프록시·VPN IP, 여러 계정을 시도한 IP, 봇 같은 트래픽 양.
- 고위험 행동(대규모 거래, 권한 설정 변경)에는 **단계 상승(step-up) MFA**.
- 관리자는 **모두 MFA 필수**. 기업 앱은 신뢰 IP 대역에서 MFA를 건너뛰게 허용 목록을 둘 수 있다.
- 지식 기반 보조 비밀(PIN, 보안 질문)은 MFA로 치지 않는다.

## 그림으로 보기
```mermaid
flowchart TD
  L["로그인 시도"] --> R{"위험 신호?"}
  R -->|없음| P["통과"]
  R -->|있음| M["MFA 요구"]
  H["고위험 행동"] --> S["단계 상승 MFA"]
```

## 예시
새 기기에서 로그인하면 패스키나 OTP를 추가로 요구.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 항상 MFA | 안전, 마찰 큼 |
| 위험 기반 MFA | 마찰 최소화 |

## 더 읽을거리
- [OWASP Cheat Sheet: Credential Stuffing Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.html) — 직접 읽음.
