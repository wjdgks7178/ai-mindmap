# specify·plan·tasks 산출물

> Spec Kit에서 `specify → plan → tasks` 명령을 차례로 실행하면 기능마다 `specs/<번호-이름>/` 폴더가 만들어지고 그 안에 `spec.md`(무엇을), `plan.md`(어떻게), `tasks.md`(할 일 목록) 등이 쌓인다.

## 쉽게 말하면
집 짓기에 비유하면, spec은 "방 3개에 남향"이라는 요구서, plan은 설계도와 자재 선택, tasks는 공정별 작업 지시서다. 에이전트는 코드부터 짜지 않고 이 세 문서를 차례로 만들며 합의한 뒤 구현한다.

## 자세히
GitHub Spec Kit의 `spec-driven.md` 문서를 직접 읽었다.
- **폴더**: 기능마다 `specs/[브랜치 이름]/`(예: `specs/003-chat-system/`). 안에 `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, `tasks.md`.
- **`/speckit.specify`**: 기존 spec들을 훑어 다음 기능 번호(001, 002, …)를 정하고, 설명에서 의미 있는 브랜치 이름을 만들어 브랜치를 자동 생성하며, 템플릿을 복사·맞춤해 `spec.md`를 쓴다.
- **spec.md**: 사용자 스토리와 인수 기준. **무엇을·왜**만 다루고 **어떻게**(기술 스택·API·코드 구조)는 쓰지 않는다. 불명확한 곳은 `[NEEDS CLARIFICATION: ...]`로 표시하고, 체크리스트로 표시가 남지 않았는지·요구가 검증 가능한지·성공 기준이 측정 가능한지 확인한다.
- **`/speckit.plan`**: spec을 읽고 `plan.md`와 보조 문서를 만든다. plan은 기술 선택과 근거, 헌법([constitution](#speckit-constitution)) 준수 점검, 요구→기술 구조 번역을 담되 상위 수준에 머물고 상세 알고리즘은 별도 파일로 뺀다. 예외가 필요하면 Complexity Tracking 절에 기록한다.
  - `research.md`: 라이브러리·기술 비교(예: WebSocket 라이브러리 후보). `data-model.md`: 엔티티 스키마. `contracts/`: API 명세(REST·이벤트). `quickstart.md`: 핵심 검증 시나리오.
- **`/speckit.tasks`**: `plan.md`(필수)와 있으면 `data-model.md`·`contracts/`·`research.md`를 읽어 `tasks.md`를 쓴다. 템플릿 규칙: 한 줄 `- [ ] T### [P?] [US?] 설명 + 파일 경로`, 단계는 설정 → 기초 → 사용자 스토리별 → 마무리 순.
- **확인 못 한 것**: 위 폴더 구조는 설계 문서의 예시이며, 최신 릴리스에서 이름·위치가 달라졌는지는 이번에 레포 본문으로 확인하지 못했다(메인 README는 `/speckit-` 접두 이름을 쓰고 폴더는 설명하지 않았다).

## 그림으로 보기
```mermaid
flowchart LR
  A["/speckit.specify"] --> S["spec.md<br/>무엇을·왜"]
  S --> B["/speckit.plan"]
  B --> P["plan.md<br/>research·data-model<br/>contracts·quickstart"]
  P --> C["/speckit.tasks"]
  C --> T["tasks.md<br/>T001, T002 ..."]
```

```mermaid
flowchart TB
  F["specs/003-chat-system/"] --> F1["spec.md"]
  F --> F2["plan.md"]
  F --> F3["research.md"]
  F --> F4["data-model.md"]
  F --> F5["contracts/"]
  F --> F6["quickstart.md"]
  F --> F7["tasks.md"]
```

## 예시
```text
/speckit.specify  사용자가 대시보드 보기를 저장하고 다시 불러온다
→ 브랜치 001-saved-dashboard-views 생성, specs/001-.../spec.md 작성
/speckit.plan     React + REST 사용
→ plan.md, data-model.md, contracts/, quickstart.md
/speckit.tasks
→ tasks.md: T001 환경 설정, T005 [P] 인증 미들웨어 구현 ...
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| spec.md | 요구(무엇·왜), 기술 언급 금지 |
| plan.md | 기술 선택과 구조(어떻게) |
| tasks.md | 실행 단위 목록, 에이전트가 따라 함 |
| [병렬 작업 표시 [P]](#speckit-parallel-task-marker) | tasks.md 안의 표기 규칙 |
| [SDD](#sdd) | 방법론. 이 노드는 그 구현 도구의 산출물 |

## 더 읽을거리
- [spec-driven.md (github/spec-kit)](https://raw.githubusercontent.com/github/spec-kit/main/spec-driven.md) — 직접 읽음.
- [templates/commands/tasks.md](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md) — 직접 읽음.
- [github/spec-kit 메인](https://github.com/github/spec-kit) — 직접 읽음(설치·슬래시 명령).
