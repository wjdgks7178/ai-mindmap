# 환멸의 골짜기

> 하이프 사이클에서 과열된 기대가 꺼지며 실패 사례와 실망이 쏟아지는 구간. 이후 실용적 쓰임새만 남는 "계몽의 비탈"로 이어진다.

## 쉽게 말하면
새 기술에 대한 SNS 열기가 식고 "생각보다 별로네"라는 후기가 많아지는 시기다. 기술이 죽는 때가 아니라, 진짜 쓸모 있는 사용처와 허풍이 가려지는 때다.

## 자세히
- **위치**: 5단계 중 세 번째(기술 촉발 → 기대의 정점 → 환멸의 골짜기 → 계몽의 비탈 → 생산성의 고원). → [하이프 사이클](#hype-cycle)
- **생성형 AI와 Gartner**: 2025년 Gartner 보도에 따르면 생성형 AI가 환멸의 골짜기로 미끄러지고 있다고 했다(Hype Cycle for AI 2025는 2025-06-11, Generative AI 2025는 2025-07-14 발간). 2025년 4월 보도는 2026년까지 이 국면이 이어진 뒤 변혁적 사용 사례가 나타날 것으로 예상했다고 전했다. 구매 분야 생성형 AI도 2025-07-30 골짜기에 들어갔다고 발표됐다.
- **역설적 지표**: 같은 보도는 생성형 AI 지출이 2025년 6,440억 달러로 전년 대비 76.4% 증가한다고 전했다. 환멸과 지출 증가가 공존한다.
- **한계**: 위 내용은 TechRepublic·TMCnet·HPCwire 같은 2차 보도 기반이며 Gartner 원문은 유료다. 2026년판 위치는 확인하지 못했다. 하이프 사이클 자체가 실제 주기가 아니라는 비판도 있다.
- 실무적 의미: [PoC와 운영의 간극](#poc-to-production-gap)에서 정체한 프로젝트가 늘어나는 시기와 겹친다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    P["기대의 정점"] --> T["환멸의 골짜기<br/>실패 사례 증가"] --> S["계몽의 비탈<br/>쓸모 있는 용도 선별"]
```

```mermaid
flowchart TB
    T["골짜기"] --> A["허풍 사용처 탈락"]
    T --> B["측정 가능한 성과 남음"]
```

## 예시
- 도입 전략: 골짜기에서는 큰 전사 프로젝트보다 측정 가능한 작은 업무 하나를 정해 성과를 입증.
- 교육: 과거 기술(예: 전문가 시스템, 3D TV)의 골짜기와 오늘의 생성형 AI를 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 환멸의 골짜기 | 기대 하락 구간(모델상) |
| [AI 겨울](#ai-winter) | 실제 예산·연구가 크게 줄어든 시기 |
| 버블 붕괴 | 가격 폭락. 골짜기는 반드시 폭락이 아님 |

## 더 읽을거리
- [Gartner: Gen AI is in the 'Trough of Disillusionment' (TechRepublic)](https://www.techrepublic.com/article/news-gartner-ai-predictions-2028/) — 2025 보도.
- [Gartner Says Generative AI for Procurement Has Entered the Trough (Gartner)](https://www.gartner.com/en/newsroom/press-releases/2025-07-30-gartner-says-generative-ai-for-procurement-has-entered-the-trough-of-disillusionment) — 보도자료.
