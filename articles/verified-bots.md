# 검증된 봇

> Cloudflare가 "자신이 누구이고 무엇을 하는지 투명하게 밝히고, 그 신뢰를 남용하지 않는다"고 확인한 봇·에이전트다. 검색엔진 크롤러, 모니터링 도구, 사용자 지시형 에이전트 등이 해당하며, 봇 점수와 별개로 허용 목록(allowlist)으로 취급된다.

## 쉽게 말하면
건물 출입문에서 신분증을 확인하고 방문 목적과 행동 규칙을 지키는 방문객 명단에 올린 사람이다. 명단에 올라 있으면 일반 낯선 방문객처럼 막히지 않지만, 규칙을 어기면 명단에서 빠진다.

## 자세히
(Cloudflare 문서 저장소 `cloudflare-docs`의 `bots/concepts/bot/verified-bots/index.mdx`, `bot-score.mdx`를 2026-11-29에 직접 읽음. 문서는 자주 개정되므로 최신 문서 확인 필요.)
- **정의와 두 조건**: ① 정직한 자기 식별: 웹 봇 인증(Web Bot Auth)의 암호학적 서명, 공개 IP 목록과 고정된 User-Agent, 또는 역방향 DNS로 결정적으로 신원을 밝힌다. ② 비남용 행동: `robots.txt`와 크롤 지시를 따르고 합리적인 요청 속도를 유지하며 사이트 소유자의 선호를 회피하거나 공격한 전력이 없다.
- **행동별 분류**: 검색(인덱스·RAG 구축), 에이전트(사용자 지시로 페이지 방문), 학습(모델 학습·미세조정), 거래, 데이터 수집, 보안 테스트, SEO, 광고 검증, 소셜 링크 미리보기, 피드 가져오기, 모니터링·운영 등. 검색·에이전트·학습은 모든 요금제에서 관리형 프리셋으로 조치할 수 있다.
- **운영 방식 라벨**: Direct(단일 협소 운영자가 보통 자기 인프라에서 운영, 그 운영자만 이 봇으로 요청 가능)와 Intermediary(다양한 최종 사용자가 쓰는 에이전트형 서비스로 운영자와 요청자가 다름 → 신뢰의 전이 문제). 2026-07-01부터 서명된 에이전트는 Verified로 통합되고 이 구분이 BotBase 메타데이터로 표현된다(문서).
- **등록**: 대시보드의 BotBase 제출 양식으로 신청, 상태는 검토 대기·승인·거절·취소. 승인되면 BotBase와 Cloudflare Radar의 봇 디렉터리에 나타난다. 검증 방법은 Web Bot Auth 또는 IP 검증.
- **정책 위반 예**: 검증 서비스 전용이 아닌 IP 추가, IP 유출·취약점 미패치, 온보딩 때 고지 안 한 IP 블록 추가, 공개한 목적과 다른 트래픽, 크롤 지연 지시를 존중하지 않는 AI 크롤러. 위반하면 전역 허용 목록에서 제거되며 반복 위반 시 조직의 모든 봇의 검증이 취소될 수 있다.
- **봇 점수와의 관계**: 봇 점수는 1~99(1은 거의 확실한 자동화, 99는 거의 확실한 사람). 점수 분류 중 "Verified bot"은 검색엔진 등을 구동하는 비악성 자동화 트래픽으로 별도 분류된다. 세부 점수는 Enterprise Bot Management 고객에게만 제공된다.
- **주의(제안)**: 검증은 Cloudflare 기준이다. 다른 보호 서비스는 다른 목록을 가진다. User-Agent만 믿으면 사칭될 수 있으므로 서명·IP 검증과 함께 본다.

## 그림으로 보기
```mermaid
flowchart LR
  R["요청"] --> V{"신원 검증<br/>Web Bot Auth·IP"}
  V -->|"통과"| A["Verified bot<br/>허용 목록 취급"]
  V -->|"실패"| S["봇 점수로 판단"]
```
```mermaid
flowchart TD
  A2["Verified bot"] --> B["robots.txt 준수"]
  A2 --> C["합리적 요청 속도"]
  A2 --> D["공개한 목적과 일치"]
  B --> X["위반 시 허용 목록 제거"]
```

## 예시
- 검색 노출은 유지하고 학습용 크롤러만 막고 싶은 사이트: 행동별 분류에서 Search는 허용, Training은 차단.
- 교육 활용: User-Agent만으로는 사칭을 못 막는 이유와 서명 기반 검증의 장점 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 검증된 봇 | 신원·행동이 확인된 선한 자동화 |
| 봇 점수 | 요청마다 사람일 확률(1~99) |
| [봇 점수 탐지](#bot-score-detection) | 점수 산출 방식 |

## 더 읽을거리
- [Cloudflare 문서: Verified bots (GitHub)](https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/bots/concepts/bot/verified-bots/index.mdx) — 정의·등록·정책 위반.
- [Cloudflare 문서: Bot scores (GitHub)](https://github.com/cloudflare/cloudflare-docs/blob/production/src/content/docs/bots/concepts/bot-score.mdx) — 점수와 그룹.
