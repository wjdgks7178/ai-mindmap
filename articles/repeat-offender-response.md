# 반복 위반자 대응

> AI 서비스에서 **같은 사용자가 가드레일을 우회하려는 시도를 반복할 때**, 응답을 바꾸고 속도를 제한하거나 계정을 정지하는 운영 절차다. 한 번의 거절로 끝나지 않는 *지속적 공격*에 대한 방어층이다.

## 쉽게 말하면
편의점 직원이 손님에게 "술은 미성년자에게 못 팝니다"라고 한 번 거절했는데, 그 손님이 매번 다른 핑계로 다시 와서 시도한다면 "계속하시면 출입을 제한하겠습니다"라고 경고하고 실제로 조치해야 한다. 그러려면 먼저 *같은 손님인지 알아볼 수 있어야* 한다.

## 자세히
(출처: Anthropic 문서 "Mitigate jailbreaks and prompt injections"와 OpenAI 문서 "Safety best practices"를 열어 확인, 2026-12-05. 두 문서 모두 구체적 임계값·정지 규칙은 정하지 않는다.)
- **Anthropic 권고**: 사용자가 같은 종류의 거절(예: "콘텐츠 필터링 정책에 의해 출력이 차단됨")을 여러 번 일으키면, 해당 행동이 사용 정책을 위반한다고 알리고 *응답을 조정하며 속도 제한이나 정지를 고려*하라고 한다.
- **식별이 먼저(OpenAI)**: `safety_identifier`로 사용자별 고유 문자열(이메일·사용자명은 해시해 개인정보 제외, 비로그인 미리보기는 세션 ID)을 요청에 붙인다. 이게 있으면 플래그된 요청을 *특정 사용자*로 추적할 수 있고, 없으면 조치가 그 사용자에 국한되지 않을 수 있다. 문서는 "반복적인 정책 위반은 조직 전체의 모델 접근 제한으로 이어질 수 있다"고 경고한다.
- **함께 하는 조치(OpenAI)**: 가입·로그인 요구, 필요하면 카드나 신분 확인으로 위험 낮추기, 문제 신고 경로 안내와 담당자 지정, Moderation API(무료) 활용, 사람 검토(human in the loop), 레드팀.
- **설계 요소(일반 지식)**: ① 위반 이벤트 기록(종류·시각·사용자 ID) ② 점수 누적과 단계별 대응(경고 → 쿨다운 → 기능 제한 → 정지) ③ 이의 신청 경로 ④ 오탐으로 정상 사용자를 막지 않도록 임계값 점검 ⑤ 로그의 개인정보 최소화.
- **한계**: 새 계정으로 우회할 수 있어 신원 확인·기기 신호와 함께 써야 한다(일반 지식).

## 그림으로 보기
```mermaid
flowchart TD
  R["요청"] --> G["입력·출력 가드"]
  G -->|"위반 감지"| L["위반 기록 (사용자 ID별)"]
  L --> T{"누적 횟수"}
  T -->|"1~2회"| W["정책 안내·거절"]
  T -->|"반복"| C["속도 제한·쿨다운"]
  T -->|"심각·지속"| B["정지·사람 검토"]
```
```mermaid
flowchart LR
  I["safety_identifier (해시 ID)"] --> F["플래그된 요청을 특정 사용자로 추적"]
  F --> A["해당 사용자에게만 조치"]
```

## 예시
```python
# 개념 예: 위반 누적에 따른 단계 대응
strikes = db.incr(f"strikes:{user_hash}", ttl=86400)
if strikes >= 10: suspend(user_hash); notify_reviewer()
elif strikes >= 5: throttle(user_hash, minutes=30)
elif strikes >= 3: warn("반복되는 차단 요청은 사용 정책에 위반됩니다.")
```
사내 챗봇이라면 위반 로그를 팀 담당자가 주간으로 검토하고, 교육 대상자가 단순 호기심으로 시도한 경우를 구분해 안내한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 반복 위반자 대응 | 사용자 단위로 시간에 걸친 대응 |
| [입력·출력 가드](#input-output-guard) | 요청 한 건 단위의 필터 |
| 속도 제한(rate limit) | 비용·남용 방지 목적도 포함 |
| [레드팀](#red-teaming) | 배포 전 시험(운영 대응과 다름) |

## 더 읽을거리
- [Anthropic — Mitigate jailbreaks and prompt injections](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks) — 반복 위반자 대응 권고(열어 확인).
- [OpenAI — Safety best practices](https://developers.openai.com/api/docs/guides/safety-best-practices) — safety_identifier와 조직 단위 제한 경고(열어 확인).
