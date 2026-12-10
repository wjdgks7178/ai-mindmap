# robots.txt와 AI 크롤러

> robots.txt는 **사이트 운영자가 "이 크롤러는 이 경로에 접근하지 마세요"라고 요청하는 텍스트 파일**이다. AI 시대에는 학습용 수집, 검색용 수집, 사용자 요청 방문을 **서로 다른 봇 이름으로 구분해 각각 허용·거부**한다. 다만 법적·기술적 강제가 아니라 **요청(신호)**이다.

## 쉽게 말하면
가게 문 앞에 "영업 사원 출입 금지, 단골 손님은 환영"이라는 안내문을 붙여 두는 것이다. 예의 바른 방문자는 따르지만, 안내문이 자물쇠는 아니라서 무시하는 사람을 막지는 못한다.

## 자세히
(RFC 9309, OpenAI 크롤러 문서, Anthropic 고객센터 문서 직접 확인, 2026-12-10. 봇 이름·동작은 문서 시점 기준이며 변경될 수 있다.)
- **표준**: RFC 9309(2022, IETF 표준 트랙)가 1994년 Koster가 정한 로봇 배제 프로토콜을 명문화했다. 규칙은 크롤러가 **따르도록 요청받는** 것이며 **"접근 권한 부여(authorization)가 아니다."** 보안 고려 사항에서도 **유효한 콘텐츠 보안 수단을 대체하지 못하며**, robots.txt에 경로를 나열하면 오히려 공개되어 발견되기 쉬워진다고 경고한다(접근 통제는 HTTP 인증 등으로). 크롤러는 robots.txt를 24시간까지 캐시할 수 있고 파싱 한도는 최소 500KiB.
- **OpenAI 봇(문서)**: **OAI-SearchBot**(ChatGPT 검색 결과 노출용), **GPTBot**(생성형 AI 기반 모델 학습에 쓰일 수 있는 콘텐츠 수집; 거부하면 학습에 쓰지 말라는 신호), **ChatGPT-User**(사용자 요청 시 방문, 자동 크롤링이 아님; **사용자가 시작한 동작이라 robots.txt 규칙이 적용되지 않을 수 있음**), OAI-AdsBot(광고 랜딩 페이지 검증, 학습에 쓰지 않음). **각 설정은 독립적**이라 OAI-SearchBot은 허용하고 GPTBot은 막는 식이 가능하다. 검색 설정 변경 반영에는 약 24시간.
- **Anthropic 봇(고객센터 문서)**: **ClaudeBot**(모델 학습 후보 데이터 수집; 제한하면 향후 자료를 학습 데이터셋에서 제외하라는 신호), **Claude-User**(사용자 질문 때 사이트 방문; 막으면 사용자 지시 검색에서 가시성 감소), **Claude-SearchBot**(검색 결과 품질 향상).
- **설정 예**:
  ```
  User-agent: GPTBot
  Disallow: /
  User-agent: ClaudeBot
  Disallow: /
  User-agent: OAI-SearchBot
  Allow: /
  ```
- **한계**: ① 준수는 자발적이다 ② 이미 수집된 과거 데이터는 되돌리지 못한다 ③ 사용자 대리 방문 봇은 규칙 적용이 다를 수 있다 ④ 봇 이름이 계속 늘어난다 ⑤ 학습 거부와 검색 노출은 별개라 균형을 정해야 한다. 강한 통제가 필요하면 IP 차단, 로그인, 계약(이용약관)을 쓴다. 같은 맥락의 관련 신호: [옵트아웃 규약](#consent-protocols).

## 그림으로 보기
```mermaid
flowchart TD
  C["AI 회사 크롤러"] --> R["robots.txt 확인"]
  R --> A{"내 봇 이름에 Disallow?"}
  A -->|"예"| S["수집 안 함<br/>(자발적 준수)"]
  A -->|"아니오"| F["수집"]
```
```mermaid
flowchart LR
  B["봇 종류"] --> B1["학습용: GPTBot·ClaudeBot"]
  B --> B2["검색용: OAI-SearchBot·Claude-SearchBot"]
  B --> B3["사용자 요청: ChatGPT-User·Claude-User"]
```

## 예시
- 언론사: 학습용 봇(GPTBot, ClaudeBot)은 막고 검색용 봇(OAI-SearchBot, Claude-SearchBot)은 허용해 AI 검색 노출은 유지.
- 교육 실습: 자기 회사 사이트의 robots.txt를 열어 AI 봇 이름이 어떻게 처리되는지 점검하고 정책안을 작성해 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| robots.txt | 크롤러에 대한 요청(신호), 강제력 없음 |
| 이용약관(ToS) | 계약 조건, [robots.txt와 ToS](#robots-txt-vs-tos)는 별개 |
| 인증·IP 차단 | 실제 접근 통제 수단 |
| [동의 규약](#consent-protocols) | 학습 사용 거부를 알리는 여러 방법 |

## 더 읽을거리
- [RFC 9309: Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html) — 표준 정의와 보안 고려, 직접 읽음.
- [OpenAI: Overview of OpenAI Crawlers](https://platform.openai.com/docs/bots) — GPTBot·OAI-SearchBot·ChatGPT-User, 직접 읽음.
- [Anthropic: crawler and site owner controls](https://support.anthropic.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) — ClaudeBot 등, 직접 읽음.
