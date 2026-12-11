# 크롤러 IP 공개 목록

> 크롤러 IP 공개 목록은 AI 회사가 **자사 봇이 쓰는 IP 대역을 JSON으로 공개**해, 사이트 운영자가 "User-Agent에 GPTBot이라고 적힌 요청이 진짜 그 회사에서 온 것인지" 확인할 수 있게 하는 장치다.

## 쉽게 말하면
택배 기사가 "OO택배입니다"라고 말해도 진짜인지 알 수 없을 때, 회사가 공개한 "우리 기사 사원증 번호 목록"과 대조하는 것과 같다. 이름(User-Agent)은 누구나 적을 수 있지만 출발 IP는 쉽게 속일 수 없다.

## 자세히
(OpenAI 봇 문서, Anthropic 크롤러 안내를 읽고, 공개 JSON을 직접 내려받아 구조와 매칭을 실행해 확인, 2026-12-11. IP 대역은 수시로 바뀌므로 아래 개수는 확인 시점 값이다.)
- **OpenAI**: 봇별 JSON — `openai.com/searchbot.json`(OAI-SearchBot), `openai.com/gptbot.json`(GPTBot), `openai.com/chatgpt-user.json`(ChatGPT-User), `openai.com/adsbot.json`. OAI-SearchBot이 검색에 노출되려면 robots.txt 허용과 함께 **OpenAI가 공개한 IP 대역의 요청을 허용**해야 한다고 문서가 안내한다.
- **Anthropic**: `claude.com/crawling/bots.json`에 Anthropic 트래픽의 IP가 공개돼 있다. Anthropic은 **IP 주소로 막는 것을 권하지 않는다.** IP 차단이 봇이 robots.txt를 읽는 것까지 방해해 옵트아웃이 제대로·안정적으로 작동하지 않을 수 있기 때문이다. 차단은 robots.txt로 하라는 취지다.
- **JSON 구조(직접 확인)**: 최상위에 `creationTime`과 `prefixes` 배열이 있고, 각 항목은 `{"ipv4Prefix": "20.171.206.0/24"}` 같은 CIDR 대역이다. 직접 내려받은 시점에 GPTBot 파일은 생성일 2026-09-22, IPv4 대역 18개, Claude 파일은 생성일 2026-12-08, 대역 15개였다(수치는 변동).
- **검증 코드(직접 실행)**
  ```python
  import json, ipaddress, urllib.request
  d = json.load(urllib.request.urlopen("https://openai.com/gptbot.json"))
  nets = [ipaddress.ip_network(p["ipv4Prefix"]) for p in d["prefixes"] if "ipv4Prefix" in p]
  ok = lambda ip: any(ipaddress.ip_address(ip) in n for n in nets)
  ok("20.171.206.55")  # True, ok("8.8.8.8") → False
  ```
  (일부 사이트는 브라우저형 User-Agent 없이 접근을 막으므로 헤더를 지정해야 할 수 있다.)
- **운영 방식**: ① 서버 로그의 User-Agent와 접속 IP를 목록과 대조해 **위조 봇을 구분**한다 ② 목록은 **주기적으로(예: 매일) 다시 내려받아** 갱신한다(파일에 생성일이 있어 변경 감지에 쓸 수 있다) ③ 위조로 판명된 요청에는 차단·속도 제한 ④ IPv6 대역(`ipv6Prefix`)도 있을 수 있다(구조는 회사별로 다를 수 있음).
- **허용 목록 vs 차단**: 검색 노출을 원하면 해당 봇 IP를 방화벽·WAF에서 **허용**하고, 학습 수집을 막으려면 robots.txt로 요청하고 위조 요청은 IP 불일치로 걸러 낸다. Anthropic처럼 IP 차단만으로는 옵트아웃 신호가 전달되지 않을 수 있다는 점을 유의한다.
- **한계**: 사용자 요청 방문 봇은 제3자 인프라를 거칠 수 있어 목록이 불완전할 수 있다(일반 주의). 목록을 신뢰의 유일한 근거로 쓰지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  R["요청: User-Agent GPTBot"] --> C{"IP가 공개 대역 안?"}
  C -->|"예"| T["진짜 봇으로 판단"]
  C -->|"아니오"| F["위조 의심: 차단·제한"]
  J["공개 JSON<br/>주기적 갱신"] --> C
```
```mermaid
flowchart TD
  P["JSON prefixes"] --> N["CIDR 대역 목록"]
  N --> M["요청 IP가 대역에 속하는가"]
  M --> L["로그에 진짜/가짜 표시"]
```

## 예시
- WAF 규칙: `User-Agent`가 GPTBot인데 IP가 `gptbot.json` 대역 밖이면 403.
- 검색 노출 점검: OAI-SearchBot IP 대역이 방화벽에서 막혀 있지 않은지 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| IP 공개 목록 | 봇 신원 확인용 대역 정보 |
| User-Agent | 봇이 스스로 밝히는 이름(위조 가능) |
| [robots.txt](#robots-not-authorization) | 방문 요청 규칙(접근 통제 아님) |
| IP 차단 | 강한 차단 수단이지만 옵트아웃 신호 전달에는 부적합할 수 있음 |

## 더 읽을거리
- [OpenAI 봇 문서](https://developers.openai.com/api/docs/bots) — 봇별 JSON 목록, 직접 읽음.
- [Anthropic 크롤러 안내](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) — IP 차단 비권장·bots.json, 직접 읽음.
