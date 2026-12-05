# DeepMind AGI 수준 틀

> Google DeepMind 연구진이 2023년 11월 발표한 논문 「Levels of AGI」의 틀. 성능(깊이)·일반성(폭)·자율성을 단계로 나눠 AGI 진척을 공통 언어로 재려 한다.

## 쉽게 말하면
자율주행에 0~5단계 등급이 있듯이, "AGI인가 아닌가"의 흑백 논쟁 대신 "지금 몇 단계인가"로 말하자는 제안이다.

## 자세히
- **출처**: 논문 arXiv 2311.02462(2023년 11월 공개, 2024년 1월 개정, ICML 2024). 자율주행 단계에 비유했고, 모델 비교·위험 평가·진척 측정을 위한 공통 언어를 목표로 한다.
- **설계 원칙**: 메커니즘이 아닌 능력에 집중, 일반성과 성능을 따로 평가, 종착점이 아닌 도중의 단계를 정의.
- **성능 단계**: emerging(숙련되지 않은 사람과 같거나 약간 나음) → competent(숙련 성인의 50 백분위 이상) → expert(90 백분위 이상) → virtuoso(99 백분위 이상) → superhuman(사람 100%를 능가). 논문 표 기준이며 0단계는 No AI. 자세한 내용은 [좁은 AI·AGI·ASI](#narrow-vs-agi).
- **자율성 단계**: tool → consultant → collaborator → expert → agent.
- **분류 예**: LLM(ChatGPT, LLaMA 2)을 emerging AGI로 분류했다고 전해진다. 주장: 이 분류는 논문 시점(2023) 기준이며 이후 모델에는 달라질 수 있다.
- 자율성 단계는 [에이전트 루프](#agent-loop)와 [하네스](#harness) 설계에서 사람의 개입 수준을 정할 때 참고가 된다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    E["emerging"] --> C["competent"] --> X["expert"] --> V["virtuoso"] --> S["superhuman"]
```

```mermaid
flowchart LR
    T["tool"] --> CO["consultant"] --> CL["collaborator"] --> EX["expert"] --> AG["agent"]
```

## 예시
- 교육: 사내 AI 도구를 "성능 단계 × 자율성 단계" 표에 배치해 보고, 어디까지 맡길지 토론.
- 도입: 벤더의 "AGI급" 홍보를 이 틀의 질문(어떤 과제, 몇 %)으로 되받는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 이 틀 | 성능·자율성 단계표 |
| [좁은 AI·AGI·ASI](#narrow-vs-agi) | 큰 범주 구분 |
| [AGI 정의 논쟁](#agi-definition-debate) | 정의 자체의 이견 |

## 더 읽을거리
- [Levels of AGI 논문(arXiv)](https://arxiv.org/abs/2311.02462) — 원 논문. 단계 정의는 본문 확인 권장.
- [DeepMind 출판 페이지](https://deepmind.google/research/publications/levels-of-agi-for-operationalizing-progress-on-the-path-to-agi) — 논문 소개.
