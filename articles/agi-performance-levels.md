# AGI 성능 단계

> DeepMind 「Levels of AGI」의 성능(깊이) 축: No AI → Emerging → Competent → Expert → Virtuoso → Superhuman. 기준은 숙련 성인 대비 백분위이며, 좁은 AI와 범용 AI를 따로 분류한다.

## 쉽게 말하면
시험 석차로 등급을 매기는 것과 같다. 그리고 두 줄로 매긴다: "한 과목만 보는 학생(좁은)"과 "전 과목을 보는 학생(범용)". 체스 챔피언 AI가 5단계여도 범용 AI는 아직 1단계일 수 있다.

## 자세히
(arXiv 2311.02462 표 기준)
| 단계 | 정의 | 좁은 AI 예 | 범용 AI 예 |
|---|---|---|---|
| 0 No AI | 없음 | 계산기, 컴파일러 | 사람이 개입하는 컴퓨팅(Mechanical Turk) |
| 1 Emerging | 숙련되지 않은 사람과 같거나 약간 낫다 | GOFAI, SHRDLU 같은 규칙 기반 | ChatGPT, Bard, Llama 2, Gemini |
| 2 Competent | 숙련 성인의 50 백분위 이상 | Jigsaw 독성 탐지, Siri·Alexa, Watson 등 | 아직 없음 |
| 3 Expert | 90 백분위 이상 | Grammarly, Imagen, DALL-E 2 | 아직 없음 |
| 4 Virtuoso | 99 백분위 이상 | Deep Blue, AlphaGo | 아직 없음 |
| 5 Superhuman | 사람 100%를 능가 | AlphaFold, AlphaZero, Stockfish | ASI, 아직 없음 |
- 표는 2023년 논문 시점이다. 이후 모델의 위치는 달라졌을 수 있으니 최신 평가를 확인해야 한다.
- 핵심 아이디어: "일반성(폭)"과 "성능(깊이)"을 분리해 평가한다([깊이·폭](#breadth-vs-depth-capability)).
- 사례: [딥 블루](#deep-blue-1997), [AlphaGo](#alphago-2016), [AlphaZero](#alphazero)가 좁은 AI 고단계의 예.
- 자율성 축은 [AGI 자율성 단계](#agi-autonomy-levels).

## 그림으로 보기
```mermaid
flowchart LR
    E["1 Emerging"] --> C["2 Competent<br/>50 백분위"] --> X["3 Expert<br/>90"] --> V["4 Virtuoso<br/>99"] --> S["5 Superhuman<br/>100%"]
```

```mermaid
flowchart TB
    N["좁은 AI: 일부 과제에서 5단계 가능"]
    G["범용 AI: 2023년엔 1단계"]
```

## 예시
- 교육: 내가 쓰는 AI 도구 3개를 "좁은/범용 × 성능 단계" 표에 직접 배치.
- 토론: 체스 AI가 5단계인데 왜 AGI라 부르지 않는가.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 성능 단계 | 얼마나 잘하는가 |
| 일반성 | 얼마나 넓은 과제를 하는가 |
| [자율성 단계](#agi-autonomy-levels) | 사람이 얼마나 맡기는가 |

## 더 읽을거리
- [Levels of AGI (ar5iv)](https://ar5iv.labs.arxiv.org/html/2311.02462) — 성능 단계 표와 예시.
