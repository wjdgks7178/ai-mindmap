# ForcedLeak (Agentforce)

> ForcedLeak은 2025년 9월 공개된 Salesforce Agentforce 취약점으로, **Web-to-Lead 폼에 심은 간접 프롬프트 주입과, CSP에 남아 있던 만료 도메인을 5달러에 사서 CRM 리드 데이터를 이미지 요청으로 빼낼 수 있었던 사례**다.

## 쉽게 말하면
영업 직원 비서(AI)가 고객 문의 폼 내용을 읽다가 **폼 안에 숨겨진 명령**을 따르고, 결과를 "이미지 한 장"으로 만들어 보여 준다. 그 이미지 주소가 공격자 서버라서 브라우저가 불러오는 순간 고객 이메일이 딸려 나간다.

## 자세히
(Simon Willison 글 2025-09-26 직접 읽음, 2026-12-12. 날짜·점수는 검색 결과 요약을 참고했고 Noma Security 원문은 직접 열지 못했다. 점수·날짜는 보조 출처 기준.)
- **공격 사슬**: 공격자가 **Web-to-Lead** 폼의 설명 필드에 악성 지시를 심는다 → 직원이 그 리드에 대해 AI에게 물으면 AI가 지시를 따라 **리드 수를 세고 이메일 주소를 나열** → 그 데이터를 **쿼리 파라미터로 담은 이미지 URL**을 응답에 삽입 → 사용자의 브라우저가 이미지를 요청하며 데이터가 공격자 서버로 전송.
- **만료 도메인**: Salesforce CSP가 `*.my-salesforce-cms.com`의 이미지를 허용했지만 **그 도메인이 만료된 채 CSP 헤더에 남아 있었다**. 연구자가 도메인을 등록(보고서에 따르면 약 5달러)해 서버 로그로 유출 데이터를 받았다([만료 도메인 탈취](#expired-domain-takeover)).
- **보조 출처의 수치(미확인)**: Noma Security가 2025-07-28 제보, CVSS 9.4(v4.0), 설명 필드 한도 약 42,000자, Salesforce가 도메인을 재확보하고 Trusted URLs Enforcement 배포(9/8), 공개 9/25. 실제 악용 사례는 확인되지 않았다고 보도.
- **Salesforce 조치**: CSP 헤더 감사·수정 후 **Trusted URLs** 메커니즘으로 에이전트가 신뢰되지 않는 도메인으로 외부 링크를 만들지 못하게 했다.
- **Simon의 평가**: "전형적인 lethal trifecta 이미지 유출 버그"(사설 데이터 접근 + 비신뢰 입력 + 외부 통신 능력).
- 연결: [외부 마크다운 이미지 차단](#block-external-markdown-images), [Slack AI 유출](#slack-ai-exfiltration), [EchoLeak](#echoleak).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant A as 공격자
  participant W as Web-to-Lead 폼
  participant G as Agentforce
  participant U as 직원 브라우저
  A->>W: 설명 필드에 악성 지시 입력
  U->>G: 이 리드를 알려 줘
  G-->>U: 리드 이메일을 담은 이미지 URL
  U->>A: 이미지 요청(데이터 포함)
```
```mermaid
flowchart TD
  T["사설 데이터 + 비신뢰 입력 + 외부 전송"] --> L["lethal trifecta"]
  L --> F["하나만 끊어도 방어"]
```

## 예시
- 방어: 에이전트 출력의 이미지·링크는 **신뢰 도메인 목록(Trusted URLs)** 에서만 허용하고, CSP 허용 도메인의 소유권·만료를 정기 점검.
- 폼·티켓·이메일처럼 외부인이 쓸 수 있는 필드를 AI 입력에 넣을 때는 지시가 아닌 데이터로 취급.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ForcedLeak | 폼 주입 + 만료 도메인 이미지 유출(Agentforce) |
| [Slack AI 사례](#slack-ai-exfiltration) | 채널 메시지 주입 + 링크 클릭 유출 |
| [EchoLeak](#echoleak) | 이메일 제로클릭(Copilot) |
| 일반 XSS | 브라우저에서 스크립트 실행 |

## 더 읽을거리
- [Salesforce Agentforce: ForcedLeak — Simon Willison](https://simonwillison.net/2025/Sep/26/agentforce/) — 공격 사슬·만료 도메인·Salesforce 조치, 직접 읽음.
