# 단계 상승 MFA

> **대규모 거래나 권한 설정 변경 같은 고위험 행동에서 추가 인증을 다시 요구**하는 방식. 로그인에 한 번 통과했더라도 위험한 행동 앞에서 다시 확인한다.

## 쉽게 말하면
은행 앱에 로그인했어도 큰 금액 이체 때는 OTP를 한 번 더 묻는 것이다.

## 자세히
(OWASP 방어 치트시트 직접 확인.)
- 문서: 대규모 거래, 권한 구성 변경 같은 **고위험 행동**에는 **단계 상승(step-up) MFA**를 요구한다.
- **관리자는 모두 MFA 필수**, 기업 앱은 신뢰 IP 대역에서 MFA를 건너뛰게 허용 목록을 둘 수 있다.
- 보조 PIN·보안 질문 같은 **지식 기반 비밀은 MFA로 치지 않는다**. 보조 비밀을 쓴다면 선택한 문자만이 아니라 **전체 비밀**을 검증하고 보안 질문은 피한다.
- [위험 기반 MFA](#risk-based-mfa)와 함께 쓰는 것이 일반적이다.

## 그림으로 보기
```mermaid
flowchart TD
  A["로그인 완료"] --> H{"고위험 행동?"}
  H -->|예| S["추가 MFA 요구"]
  H -->|아니오| OK["진행"]
```

## 예시
관리자 화면에서 역할 변경을 누르면 패스키로 재인증.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 로그인 MFA | 진입 시 |
| 단계 상승 MFA | 위험 행동 시 |

## 더 읽을거리
- [OWASP Cheat Sheet: Credential Stuffing Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.html) — 직접 읽음.
