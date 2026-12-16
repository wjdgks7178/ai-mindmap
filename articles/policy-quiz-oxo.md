# 정책 O/X 퀴즈

> AI 사용 정책을 **짧은 O/X 문제로 풀며 체험**하는 실습. 오늘 지도에서 출처를 열어 확인한 사실만으로 만든 문제와 해설이다.

## 쉽게 말하면
규정집을 읽는 대신 "이 경우 맞나 틀리나"를 답해 보면 어디가 헷갈리는지 바로 드러난다. 정답을 맞히는 것보다 해설을 읽으며 근거를 확인하는 것이 목적이다.

## 자세히
**문제(O 또는 X 먼저 정하고 해설 보기)**
1. AI 챗봇은 학술지 논문의 공저자로 이름을 올릴 수 있다. → **X.** ICMJE는 AI가 저자 요건인 책임을 질 수 없어 저자로 올리지 못한다고 한다([공개 대상](#disclosure-audience)).
2. 승인된 도구라면 고객 개인정보를 그대로 붙여 넣어도 된다. → **X.** 정책 템플릿들은 PII를 포함한 금지 입력 분류를 두고 승인 도구에도 적용되는 경우가 많다([입력 금지 정보 규칙](#input-restriction-rules)).
3. 입력 필터를 만들 때 Base64를 디코딩한 결과를 검사용으로만 쓰고 모델에 그대로 넘기지 않는다. → **O.** OWASP는 디코딩을 검사 전용으로 쓰라고 한다([입력 정규화 방어](#input-normalization-defense)).
4. SQLite에서 큰따옴표 열 이름을 오타 내면 항상 "no such column" 오류가 난다. → **X.** 기본 설정에서는 문자열로 취급되어 오류 없이 이상한 결과가 나올 수 있다([SQLite 인용 식별자](#sqlite-quoted-identifier-as-string)).
5. 매개변수 바인딩을 쓰면 남의 문서를 읽는 것도 막힌다. → **X.** 바인딩은 SQL 주입 방어이지 권한 검사가 아니다([바인딩≠권한](#binding-not-authorization)).
6. Claude API에서 정책상 거절은 HTTP 오류로 와서 오류율 지표에 잡힌다. → **X.** HTTP 200과 `stop_reason: refusal`로 오므로 따로 추적해야 한다([거절은 HTTP 200](#refusal-http-200)).
7. 에이전트에 비공개 데이터·신뢰할 수 없는 콘텐츠·외부 통신을 한꺼번에 주면 위험하다. → **O.** "치명적 3요소"([도구 위험 속성 표](#tool-risk-table)).
8. 모델을 바꿀 때는 이전 모델에서 센 토큰 수를 그대로 비용 계산에 써도 된다. → **X.** 새 토크나이저는 같은 텍스트에서 약 30% 더 많은 토큰이 나올 수 있다고 문서가 말한다([예산 예약](#budget-reservation)).
- 활용: 수강생이 한 문제씩 O/X를 정하고 해설의 근거 링크를 직접 열어 확인한다.
- 주의: 정답은 2026-12 기준 해당 문서의 내용이며 규정·모델은 바뀔 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["문제"] --> A["O/X 선택"]
  A --> E["해설과 근거 링크"]
  E --> L["헷갈린 개념 복습"]
```
```mermaid
flowchart TD
  W["오답"] --> R["근거 문서 열기"] --> U["정책 문구 이해"]
```

## 예시
- 팀 워크숍: 8문제를 슬라이드로 띄우고 손들어 O/X 투표 후 해설.
- 교육 활용: 틀린 문제를 모아 우리 회사 정책 초안의 보완점으로 삼기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정책 O/X 퀴즈 | 체험형 점검 |
| [사내 AI 사용 정책 틀](#ai-use-policy-template) | 정책 문서 골격 |
| 시험(평가) | 점수화·인증 목적 |
| 사례 토론 | 정답이 하나로 정해지지 않는 논의 |

## 더 읽을거리
- [OWASP LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) — 3번 근거.
- [Handle streaming refusals (Anthropic)](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals) — 6번 근거.
