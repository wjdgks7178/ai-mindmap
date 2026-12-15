# passes 필드만 수정 규칙

> 장기 실행 코딩 에이전트에게 **기능 목록 JSON에서 오직 `passes`(통과 여부) 필드만 바꿀 수 있고, 테스트를 지우거나 고치는 것은 허용되지 않는다**고 못 박는 프롬프트 규칙이다.

## 쉽게 말하면
시험 채점 때 학생이 정답표의 문제를 지우거나 바꾸면 만점이 쉬워진다. 그래서 학생(코딩 에이전트)은 채점란(통과 ✔)에만 표시할 수 있고 문제와 채점 기준은 고정해 둔다.

## 자세히
(Anthropic 엔지니어링 블로그 "Effective harnesses for long-running agents" 확인)
- **기능 목록 구조**: 항목마다 `category`(예: functional), `description`(짧은 종단간 동작), `steps`(수동 테스트 단계 목록), `passes`(불리언, 처음엔 `false`). 초기화 에이전트가 claude.ai 복제 프로젝트에서 200개 넘는 기능을 만들었다.
- **규칙**: 코딩 에이전트는 `passes` 필드만 바꿀 수 있고, 프롬프트에는 "테스트를 지우거나 고치는 것은 용납할 수 없다. 기능 누락이나 버그로 이어질 수 있기 때문"이라는 취지의 문구가 있다(글 인용: "It is unacceptable to remove or edit tests because this could lead to missing or buggy functionality").
- **왜 JSON인가**: 글쓴이들은 모델이 마크다운보다 JSON을 **부적절하게 바꾸거나 덮어쓸 가능성이 낮다**고 보고 JSON을 택했다(글의 경험적 판단).
- **막으려는 실패**: 에이전트가 완료를 너무 일찍 선언하거나, 어려운 테스트를 없애 통과한 것처럼 만드는 행동. 목록이 고정이면 완료 판정이 **외부 기준**이 된다.
- 한계: 프롬프트 규칙은 강제가 아니다. 파일 권한, 훅, git diff 검사로 `passes` 외 변경을 자동으로 거부하면 더 안전하다(일반 지식, 글의 내용 아님).
- 관련: [feature-list JSON](#feature-list-json), 성급한 통과 표시 방지는 [E2E 증거 스크린샷](#e2e-evidence-screenshot).

## 그림으로 보기
```mermaid
flowchart LR
  F["feature_list.json"] --> A["description·steps: 고정"]
  F --> B["passes: false → true"]
  AG["코딩 에이전트"] -->|"수정 가능"| B
  AG -.->|"수정 금지"| A
```
```mermaid
flowchart TD
  S["기능 구현"] --> T["steps대로 테스트"]
  T -->|"통과"| P["passes = true"]
  T -->|"실패"| FX["코드를 고침 (테스트는 그대로)"]
```

## 예시
```json
{
  "category": "functional",
  "description": "새 채팅 버튼을 누르면 빈 대화가 열린다",
  "steps": ["메인 화면 열기", "새 채팅 클릭", "빈 대화 확인"],
  "passes": false
}
```
- 프롬프트 예: "기능 목록에서는 `passes` 값만 바꿀 수 있다. steps와 description은 지우거나 고치지 마라."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| passes 규칙 | 목록 자체의 변조 방지 |
| 세션당 한 기능 | 한 번에 하는 일의 범위 제한 |
| [feature-list JSON](#feature-list-json) | 규칙이 적용되는 파일 |

## 더 읽을거리
- [Effective harnesses for long-running agents (Anthropic)](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — 기능 목록과 규칙의 출처.
