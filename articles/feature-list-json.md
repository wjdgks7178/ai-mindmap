# 기능 목록 JSON

> 장기 실행 코딩 에이전트에게 **"만들 기능 전체와 각각의 통과 여부"를 JSON 파일로** 주는 방법. 에이전트가 너무 일찍 "다 했다"고 선언하는 것을 막는다.

## 쉽게 말하면
체크리스트가 있는 공사 현장이다. 항목마다 "검사 통과(passes)" 칸이 있고, 시공자는 그 칸만 체크할 수 있다. 항목을 지우거나 기준을 낮추는 것은 금지다.

## 자세히
Anthropic의 「Effective harnesses for long-running agents」를 열어 확인했다.
- 구조: 첫 세션의 **초기화 에이전트**가 기능 목록 파일을 만든다. 예시로 claude.ai 복제 프로젝트에서 **200개 넘는 기능**을 만들었고, 각 항목에 category, description, **테스트 단계**, `passes: false` 필드를 두었다.
- 규칙: 코딩 에이전트는 **`passes` 상태만** 바꿀 수 있다. 프롬프트에 "테스트를 지우거나 고치는 것은 용납할 수 없다"고 명시.
- **JSON을 쓴 이유**: 모델이 마크다운보다 JSON을 부적절하게 고칠 가능성이 낮다고 팀이 판단했다.
- 효과: 각 세션이 **한 기능**에 집중하고, 다 끝났다는 성급한 선언을 막는다. 아직 `false`인 항목이 남아 있으면 일이 안 끝난 것이다.
- 상호 보완: 진행 로그와 git 커밋이 상태를 알리고([세션 시작 루틴](#session-startup-routine)), 완료는 [브라우저 E2E](#browser-e2e-for-agents)로 확인한다.
- 한계: 이 글은 해당 블로그의 한 사례이며 다른 영역(과학 연구, 금융 모델링)으로 일반화되는지는 글에서도 열린 질문이다.

## 그림으로 보기
```mermaid
flowchart LR
  I["초기화 에이전트"] --> F["기능 목록 JSON: passes=false"]
  F --> C["코딩 에이전트: 한 기능 구현"]
  C --> T["검증 후 passes=true"]
  T --> F
```
```mermaid
flowchart TD
  R["규칙"] --> R1["수정 가능: passes만"]
  R --> R2["금지: 항목 삭제·테스트 편집"]
```

## 예시
```json
{"category":"functional","description":"새 채팅 버튼으로 새 대화 생성",
 "steps":["메인 화면 열기","새 채팅 클릭","빈 대화 표시 확인"],"passes":false}
```
- 사내 AI 개발 실습: 만들 앱의 기능 20개를 JSON으로 적고 에이전트가 하나씩 통과시키게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기능 목록 JSON | 완료 기준을 명시한 체크리스트 |
| 진행 로그 | 무엇을 했는지 기록 |
| 이슈 트래커 | 사람이 쓰는 작업 관리 |
| [초기화·코딩 에이전트](#initializer-coding-agent) | 상위 노드 |

## 더 읽을거리
- [Effective harnesses for long-running agents (Anthropic)](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — 원문.
