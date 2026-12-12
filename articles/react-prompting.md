# ReAct 프롬프팅

> ReAct(Yao 외, 2022)는 **LLM이 "생각(Thought) → 행동(Action) → 관찰(Observation)"을 번갈아 하며 도구를 쓰고 그 결과로 다음 생각을 이어 가는 에이전트 프롬프트 패턴**이다. Reasoning + Acting의 줄임말이다.

## 쉽게 말하면
탐정이 "범인은 정원사가 아닐까(생각) → 정원사 알리바이를 조회한다(행동) → 그날 외출 기록이 있다(관찰) → 그렇다면…(다음 생각)"으로 진행하는 것과 같다. 생각만 하거나 행동만 하지 않고 **둘을 번갈아** 한다.

## 자세히
(arXiv 2210.03629 초록 직접 읽음, 2026-12-12.)
- **핵심**: 추론 흔적(reasoning trace)과 과제별 행동을 **교차 생성**한다. 추론은 계획 수립·진행 추적·예외 처리에, 행동은 외부 소스에서 정보를 얻는 데 쓰인다. 이전에는 둘을 따로 연구했다.
- **질의응답·사실 검증**: HotpotQA와 FEVER에서 간단한 **Wikipedia API**를 조회해, [생각의 사슬](#chain-of-thought)만 쓸 때보다 **환각과 오류 전파가 줄었다**고 보고.
- **의사결정**: ALFWorld와 WebShop에서 모방·강화학습 방식보다 **절대 성공률 34%p, 10%p** 앞선다.
- **장점**: 맥락 속 예시 **한두 개**만으로 작동하고, 풀이 과정이 해석하기 쉽다.
- **오늘날의 위치**: 도구 호출 에이전트·[에이전트형 검색](#agentic-retrieval)의 기본 루프(생각→도구→관찰)의 원형이다(일반 해석). [Self-Ask](#self-ask)는 같은 계열이지만 후속 질문과 검색에 특화된 고정 표지를 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  T["Thought: 무엇이 필요한가"] --> A["Action: 도구 호출"]
  A --> O["Observation: 결과"]
  O --> T
  O --> F["충분하면 최종 답"]
```
```mermaid
flowchart TD
  C["CoT: 생각만 → 환각 가능"] --> R["ReAct: 생각+행동 → 외부 근거"]
  A2["행동만 → 계획 부족"] --> R
```

## 예시
```
Thought: 에펠탑 설계자의 출생지를 알아야 한다.
Action: search["Gustave Eiffel birthplace"]
Observation: Dijon, France
Thought: 이제 답할 수 있다.
Answer: 디종
```
사내에서는 사내 검색·계산기·티켓 시스템 도구를 Action으로 연결.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ReAct | 생각과 도구 행동을 교차 |
| [생각의 사슬](#chain-of-thought) | 생각만 단계적으로 |
| [Self-Ask](#self-ask) | 후속 질문+검색 전용 표지 |
| Plan-and-Execute | 계획을 먼저 세우고 실행 |

## 더 읽을거리
- [ReAct (arXiv 2210.03629)](https://arxiv.org/abs/2210.03629) — 교차 추론·행동과 벤치마크 결과, 초록 직접 읽음.
