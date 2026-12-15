# AUP 집행과 위반 처리

> AUP(허용 이용 정책) 집행은 정책 위반이 의심될 때 **경고·제한·정지·종료** 같은 단계적 조치를 취하고 신고·이의 제기 경로를 두는 절차다. 오픈 모델은 라이선스 종료로, 상용 API는 계정 조치로 나타난다.

## 쉽게 말하면
헬스장 이용 규칙과 같다. 규칙을 어기면 먼저 주의를 주고, 반복되면 이용을 제한하고, 심하면 회원권을 해지한다. 다만 AI 서비스는 입구에서 자동 필터가 대신 막기도 하는데, 필터에 걸렸다고 곧바로 "규칙 위반자"가 되는 것은 아니다.

## 자세히
Anthropic 사용 정책(Usage Policy, 2026-12-08 발효로 표시된 페이지)을 직접 열어 확인했다.
- **조치 단계**: 위반이 의심되면 Anthropic은 사용자를 **경고하거나 접근을 조절(throttle)·제한·정지·종료**할 수 있다. 정책 문구는 "알게 되었을 때"가 아니라 "의심될 때"로 요건이 넓다는 보도가 있다(2차 출처).
- **차단 ≠ 위반**: 실시간 안전장치가 출력을 막을 수 있지만 "차단을 만났다는 것만으로 정책 위반을 뜻하지 않는다"고 정책이 밝힌다.
- **감시 주체**: Safeguards Team이 모니터링한다. 이중 용도 영역에는 Cyber Verification Program, Life Sciences Verification Program 같은 조정된 접근 제도가 있다(자격 조건 있음).
- **신고**: 부정확·편향·유해 출력은 usersafety@anthropic.com 또는 제품 내 피드백으로 신고. 아동 성적 학대물 등은 당국에 신고한다.
- **이의 제기**: 계정 정지 이의는 도움말에 따르면 별도 양식으로 접수한다(2차 출처). 공개된 "몇 회 위반 시 종료" 같은 횟수 기준은 찾지 못했다.
- **고위험 사용 요건**: 법률·의료·금융·고용·교육 등에서 AI의 추천이 개인에게 영향을 줄 때는 권한 있는 자격자가 검토해야 하고, 영향받는 사람에게 AI 개입을 알려야 한다. 전적으로 유리한 결정은 법이 허용하는 범위에서 사람 검토가 면제될 수 있다(정책 문구 요약).
- **오픈 모델 쪽**: Meta Llama 라이선스는 AUP 위반 시 라이선스 종료와 자료 삭제 사유가 된다고 [AUP 글](#acceptable-use-policy)에 정리돼 있다.
- 한계: 조항은 자주 개정된다. 도입 전 현행 버전과 발효일을 확인해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  D["자동 탐지<br/>분류기·패턴"] --> S{"위반 의심?"}
  S -->|"아니오"| OK["정상 이용"]
  S -->|"예"| W["경고"]
  W --> T["조절·제한"]
  T --> X["정지·종료"]
  X --> AP["이의 제기"]
```
```mermaid
flowchart TD
  B["실시간 차단"] --> N["위반으로 자동 간주 안 됨"]
  V["위반 확정·반복"] --> P["계정 조치"]
```

## 예시
- 사내 에이전트가 정책 경계 요청을 보내 차단이 반복되면, 차단 로그를 모아 업무상 정당한 사유를 정리하고 검증 프로그램·고객 지원 경로로 문의한다.
- 채용 선별에 AI 추천을 쓰는 서비스는 사람 검토 단계와 AI 사용 고지 문구를 설계에 넣는다(고위험 요건).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 출력 차단 | 한 번의 응답을 막음, 위반 확정 아님 |
| 경고·제한 | 위반 의심에 대한 경미한 조치 |
| 정지·종료 | 접근 박탈 |
| [AUP](#acceptable-use-policy) | 금지 내용을 정한 문서. 집행은 그 문서를 실제 적용하는 절차 |

## 더 읽을거리
- [Anthropic Usage Policy](https://www.anthropic.com/legal/aup) — 현행 정책 원문.
- [Anthropic Bans Can Hit Teams, APIs, and Billing Separately (DEV)](https://dev.to/simon_paxton/anthropic-bans-can-hit-teams-apis-and-billing-separately-3kkd) — 조치 범위 해설(2차).
- [Anthropic Updates Usage Policy (Unite.AI)](https://www.unite.ai/anthropic-updates-usage-policy-adding-model-abuse-and-deception-rules/) — 개정 요약(2차).
