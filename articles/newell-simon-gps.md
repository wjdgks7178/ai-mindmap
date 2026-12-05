# GPS 일반 문제 해결기

> 1957년 Simon, Shaw, Newell이 RAND에서 만든 범용 문제 해결 프로그램(General Problem Solver). 목표와의 차이를 줄이는 수단-목적 분석을 썼다.

## 쉽게 말하면
"지금 상태와 목표의 차이가 뭐지? 그 차이를 줄일 수 있는 행동은? 그 행동을 하려면 먼저 뭘 해야 하지?"를 반복해 하위 목표를 만들어 가는 사고 방식이다. 서울에서 제주도에 가려면 비행기, 비행기를 타려면 공항, 공항에 가려면 지하철…

## 자세히
- **개발**: 1957년 Herbert A. Simon, J. C. Shaw, Allen Newell, RAND Corporation. IPL로 작성.
- **방식**: 수단-목적 분석(means-ends analysis) — 하위 목표를 만들며 한 단계씩 목표로 접근.
- **특징**: 문제 지식(입력 규칙)과 푸는 전략을 분리했다.
- **한계**: 공식이나 Horn 절로 표현된 잘 정의된 문제(하노이 탑 등)는 풀었으나, 출처의 표현으로 "실세계 문제는 하나도 풀지 못했다". 탐색이 [조합 폭발](#combinatorial-explosion)에 시달렸다.
- **유산**: 이 패러다임은 Soar 인지 구조로 발전했다. 오늘 LLM 에이전트의 "계획 → 하위 작업 분해"와 닮은 아이디어다(해석, [에이전트 루프](#agent-loop)).

## 그림으로 보기
```mermaid
flowchart TB
    G["목표"] --> D["현재와의 차이 찾기"] --> A["차이를 줄일 행동 선택"]
    A --> SG["선행 조건 = 하위 목표"] --> D
```

```mermaid
flowchart LR
    L["Logic Theorist 1956"] --> GPS["GPS 1957"] --> SO["Soar"]
```

## 예시
- 교육: "제주도 여행 가기" 목표를 수단-목적 분석으로 하위 목표 트리로 쪼개는 활동.
- 비교: LLM 에이전트가 작업을 단계별로 쪼개는 방식과 대조.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GPS(일반 문제 해결기) | 1957 기호 AI 프로그램 |
| GPS(위치 시스템) | 전혀 다른 기술(이름만 같음) |
| [Logic Theorist](#logic-theorist) | 정리 증명 특화. GPS는 범용을 목표 |

## 더 읽을거리
- [General Problem Solver (Wikipedia)](https://en.wikipedia.org/wiki/General_Problem_Solver) — 방식·한계·유산.
