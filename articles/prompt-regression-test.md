# 프롬프트 회귀 테스트

> 프롬프트나 모델을 바꿀 때 **이전에 잘 되던 사례들이 여전히 잘 되는지** 고정된 테스트 셋으로 자동 확인하는 것. 개선하다가 다른 곳이 망가지는 일을 막는다.

## 쉽게 말하면
앱 업데이트 후 기존 기능이 안 깨졌는지 확인하는 회귀 테스트와 같다. 프롬프트 한 줄을 고쳤더니 다른 질문 유형에서 정답률이 떨어질 수 있다.

## 자세히
Anthropic 평가 문서 요지(검색 요약)와 일반 실무 관행을 정리했다.
- 전제: **성공 기준**을 정하고([SMART](#success-criteria-smart)), **엣지 케이스 포함 테스트 셋**을 만들고([엣지 케이스](#edge-case-design)), **채점 방식**을 고른다([정확 일치](#exact-match-grading)·[LLM 채점](#llm-grader-rubric)). 회귀 테스트는 이를 변경 때마다 **자동 재실행**하는 것이다.
- 언제 돌리나: 프롬프트 수정, 모델 교체·버전 변경, 도구 정의 변경, [effort](#effort-sweep) 조정.
- 설계(제안): ① 테스트 셋을 저장소에 버전 관리 ② 실행 스크립트 하나로 점수표 출력 ③ 이전 버전 점수와 비교, 하락 항목 표시 ④ 새로운 실패가 나오면 케이스로 추가 ⑤ 비결정성 때문에 같은 케이스를 여러 번 돌려 평균([다중 샘플](#multi-sample-eval)).
- 임계값: "전체 정확도가 2%p 이상 떨어지면 병합 금지" 같은 규칙.
- 에이전트의 경우: 코드 기반·모델 기반·사람 채점을 조합한다는 Anthropic 엔지니어링 글의 설명.

## 그림으로 보기
```mermaid
flowchart LR
  C["프롬프트·모델 변경"] --> T["테스트 셋 자동 실행"]
  T --> S["점수표"]
  S --> D{"이전보다 하락?"}
  D -->|"예"| B["병합 중단·원인 조사"]
  D -->|"아니오"| M["병합"]
```
```mermaid
flowchart TD
  F["운영 중 새 실패"] --> A["테스트 셋에 추가"]
  A --> T2["다음부터 회귀 방지"]
```

## 예시
- 프롬프트 v1 → v2 변경 시 100개 케이스를 3회 실행, 카테고리별 점수를 표로 비교.
- 모델을 새 버전으로 바꾸기 전에 같은 테스트 셋으로 점수·비용·지연 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 회귀 테스트 | 기존 동작 유지 확인 |
| 개선 평가 | 새 기능 성능 측정 |
| [효과 스윕](#effort-sweep) | 설정 강도별 측정 |
| [프롬프트 평가](#prompt-evaluation) | 상위 노드 |

## 더 읽을거리
- [Define success criteria and build evaluations (Anthropic)](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) — 평가 구성.
- [Demystifying evals for AI agents (Anthropic)](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — 채점 조합.
