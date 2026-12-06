# Lieto의 약한 AI 가설

> 이탈리아 토리노 대학의 Antonio Lieto가 주장하는 입장: 현재의 AI와 인지 모델링 연구는 "약한 AI 가설"에 부합하며, 인지에서 영감받은 시스템을 곧 강한 AI(진짜 마음)로 가정하는 것은 문제 설정이 잘못됐다는 견해. 일반 AI 대 좁은 AI 구분과는 별개의 축이다.

## 쉽게 말하면
비행기를 만들어도 새가 되는 것은 아니다. 뇌를 본뜬 인공 모델은 "마음을 이해하는 실험 도구"이지 그 자체로 마음이 되는 것은 아니라는 말이다. 그렇다면 어떤 모델이 인간 인지를 얼마나 잘 설명해 주는지를 따로 평가해야 한다.

## 자세히
- **주장(Wikipedia 「Weak artificial intelligence」 요약)**: 현재의 AI와 인지 모델링 연구는 약한 AI 가설과 맞는다. 이는 일반 대 좁은 AI의 구분과 혼동하면 안 된다. 인지에서 영감받은 AI가 강한 AI 가설을 취한다는 통념은 문제 설정이 잘못됐다고 본다. 문서는 뇌와 마음의 인공 모델이 정신 현상을 이해하는 데 쓰일 수 있다고 말하지만, 전체 논거는 적지 않는다. 출처 책은 *Cognitive Design for Artificial Minds*(Routledge, 2021)다.
- **저서의 핵심(출판사 소개)**: 인지과학과 AI의 공통 역사를 잇고, 인지 과정과 그것을 구현하는 AI 절차 사이의 등가성이 필요하다고 주장한다.
- **최소 인지 격자(MCG)**: 인공 시스템의 생물학적·인지적 타당성과 설명력을 순위 매기는 도구다. 세 차원 — 기능/구조 비율(낮을수록 좋고 기계적 설명이 가능한 구성 요소를 보임), 일반성(다룰 수 있는 과제·생물 기능 수), 성능 일치(결과·오류·반응 시간이 생물 시스템과 얼마나 같은가). 이 정리는 2022년 *Frontiers in Robotics and AI* 논문 본문에서 확인했다.
- **기능주의 비판**: 퍼트넘식 기능주의의 급진적 형태는 기능적 동등성이면 충분하다고 보지만, Lieto는 IBM Watson이나 AlphaGo 같은 시스템이 사람이 같은 문제를 푸는 방식에 대한 설명력은 없다고 본다. 구조적 접근은 "기능+생물학적 제약"을 요구해 직접적 설명 역할을 목표로 한다.
- **이 노드의 한계**: 약한/강한 AI라는 용어를 Lieto가 직접 쓴 원문 문장은 확인하지 못했다. 위의 약한 AI 가설 서술은 위키백과 요약에 의존하며, 열어 본 Frontiers 논문은 약한/강한 AI를 언급하지 않는다. Searle 식 용법과의 관계는 [Searle의 강한 AI](#searle-strong-ai)와 함께 읽는다.

## 그림으로 보기
```mermaid
flowchart LR
    M["뇌·마음의 인공 모델"] --> U["정신 현상을 이해하는 도구"]
    M -.-> X["마음 그 자체는 아님"]
```

```mermaid
flowchart TB
    G["최소 인지 격자 MCG"] --> A["기능 / 구조 비율"]
    G --> B["일반성"]
    G --> C["성능 일치"]
```

## 예시
- LLM이 사람과 비슷한 답을 내도 같은 방식으로 계산한다는 증거는 아니라는 논의(MCG 기반 비판, 2026 논문 소개)에서 이 격자를 쓴다.
- 교육: 같은 문제를 푸는 두 모델을 비교하고 결과 일치 여부와 내부 방식 유사성을 따로 평가해 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Lieto의 약한 AI 가설 | 인지 모델은 마음 이해용 도구 |
| [Searle의 강한 AI](#searle-strong-ai) | 진짜 마음을 가진 프로그램이라는 입장(Searle은 부정) |
| 좁은 AI 대 일반 AI | 과제 범위의 구분, 다른 축 |
| [강한 AI 대 약한 AI](#strong-vs-weak-ai) | 용어 혼동을 정리하는 개요 |

## 더 읽을거리
- [Analyzing the Explanatory Power of Bionic Systems With the Minimal Cognitive Grid (Frontiers, 2022)](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2022.888199/full) — MCG 세 차원(본문 직접 확인).
- [Cognitive Design for Artificial Minds (Routledge)](https://www.routledge.com/p/book/9781138207950) — 책 소개와 목차.
- [Weak artificial intelligence (Wikipedia)](https://en.wikipedia.org/wiki/Weak_artificial_intelligence) — Lieto의 견해 요약.
