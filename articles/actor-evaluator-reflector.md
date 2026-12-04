# Actor·Evaluator·Reflector 구조

> Reflexion은 **행동하는 Actor, 결과를 점수 매기는 Evaluator, 실패를 말로 분석하는 Self-Reflection** 세 역할이 시도를 반복하는 구조다. 세 역할은 모두 LLM일 수도 있고, 평가는 테스트·규칙일 수도 있다.

## 쉽게 말하면
축구 선수(Actor), 경기 결과를 기록하는 심판(Evaluator), 경기 영상을 보고 "후반에 왼쪽이 비었다"고 메모해 주는 분석 코치(Reflector)가 한 팀이다. 메모는 다음 경기 전에 읽는다.

## 자세히
(출처: Shinn 외, Reflexion 논문 arXiv:2303.11366 전문(PDF)을 열어 확인, 2026-12-04. 버전 v4, 2023-10.)
- **Actor**: 환경과 상호작용해 행동·텍스트를 낸다. 논문은 Chain-of-Thought와 ReAct를 Actor로 실험했고, 기억(mem)을 추가 문맥으로 받는다.
- **Evaluator**: 생성된 궤적(trajectory)을 입력받아 보상 점수를 계산한다. 추론 과제는 정확 일치(EM), 의사결정 과제는 미리 정한 휴리스틱, 또는 **다른 LLM 인스턴스를 평가자로** 쓰는 변형을 시험했다.
- **Self-Reflection**: LLM이 이진 성공·실패 같은 **희소한 보상 + 현재 궤적 + 기억**을 받아 구체적 문장 피드백을 만든다. 예: 행동 aᵢ가 뒤의 오류를 낳았으니 a′ᵢ를 했어야 한다. 이 피드백이 스칼라 보상보다 정보가 많다고 논문은 말한다.
- **반복**: Evaluator가 궤적이 맞다고 판단할 때까지 Actor→Evaluator→Self-Reflection 루프를 돈다. 시도마다 반성문을 기억에 덧붙인다.
- **보고된 성과(논문)**: 강한 기준선 대비 AlfWorld +22%(12회 반복), HotPotQA +20%, HumanEval +11%. 

## 그림으로 보기
```mermaid
flowchart LR
  A["Actor: 행동·생성"] --> E["Evaluator: 점수"]
  E --> R["Self-Reflection: 반성문"]
  R --> M["기억"]
  M --> A
```
```mermaid
sequenceDiagram
  participant A as Actor
  participant E as Evaluator
  participant R as Reflector
  A->>E: 시도 1 결과
  E->>R: 점수 0 (실패)
  R->>A: "4번 행동 대신 다른 길을 택할 것"
  A->>E: 시도 2 결과
```

## 예시
- 코딩: Actor가 코드를 쓰고, Evaluator가 단위 테스트를 돌리고, 실패하면 Reflector가 "경계값 0을 처리하지 않았다"라고 적어 다음 시도에 넣는다.
- 업무: 보고서 초안 → 체크리스트 점수 → "표 단위 누락" 메모 → 재작성.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Reflexion 세 역할 | 행동·평가·반성이 분리됨 |
| [Reflexion](#reflexion) | 전체 방법 |
| [에피소드 기억 버퍼](#episodic-memory-buffer) | 반성문 저장소 |
| 단순 재시도 | 이유를 분석하지 않고 다시 시도 |

## 더 읽을거리
- [Reflexion (arXiv:2303.11366)](https://arxiv.org/abs/2303.11366) — 세 모델과 기억 설계(전문 열어 확인).
