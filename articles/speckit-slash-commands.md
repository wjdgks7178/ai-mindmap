# Spec Kit 슬래시 명령

> Spec Kit이 코딩 에이전트에 심어 주는 `/speckit...` 명령 모음. 원칙(constitution) → 명세(specify) → 계획(plan) → 작업(tasks) → 구현(implement) → 수렴 점검(converge) 순서의 명세 주도 개발(SDD)을 명령 하나씩으로 나눈 것이다.

## 쉽게 말하면
식당 주문 순서로 비유하면 "이 가게의 규칙(헌장) 정하기 → 주문서 쓰기(명세) → 조리 계획 → 조리 순서표 → 조리 → 주문서와 접시 비교"다. 각 명령이 한 단계를 맡아 에이전트가 즉흥으로 만들지 않고 문서를 먼저 만들게 한다.

## 자세히
(확인: github/spec-kit README, spec-driven.md 원문(raw), 2026-12. **명령 표기 주의**: README는 하이픈 표기 `/speckit-*`, spec-driven.md는 점 표기 `/speckit.*`를 쓴다. 에이전트·버전마다 다르다.)
- **핵심 순서(README)**:
  1. `/speckit-constitution` — 프로젝트 원칙(코드 품질·테스트·유지보수성 등). 프로젝트당 한 번.
  2. `/speckit-specify` — 만들 기능과 목적 서술.
  3. `/speckit-plan` — 기술 접근(프레임워크·데이터 저장 위치).
  4. `/speckit-tasks` — 계획을 작업으로 분해.
  5. `/speckit-implement` — 작업을 바탕으로 구현.
  6. `/speckit-converge` — 결과 점검. implement와 converge를 `Converged`가 나올 때까지 반복([수렴 점검](#speckit-converge)).
- **산출물(spec-driven.md)**: `specify`는 다음 기능 번호를 고르고 의미 있는 브랜치를 만들며 `specs/[브랜치명]/` 폴더에 `spec.md`를 만든다. `plan`은 명세를 읽어 `plan.md`와 데이터 모델·API 계약·빠른 시작 문서(예시에는 `research.md`도)를 만든다. `tasks`는 `plan.md`와 있으면 `data-model.md`·`contracts/`·`research.md`를 읽어 독립 작업에 `[P]`를 붙여 `tasks.md`를 만든다. 헌장은 `memory/constitution.md`에 있고 `analyze`는 프로젝트의 구체적 헌장을 평가한다고만 서술된다.
- **보조 명령**: `clarify`, `checklist`, `analyze`는 명세의 모호함 정리, 품질 체크리스트, 일관성 분석을 위한 명령으로 알려져 있으나 이번에 읽은 문서는 상세를 설명하지 않았다(README는 SDD 워크스루에 있다고만 안내).
- **확장 명령(README)**: 버그 수정 `/speckit-bug-assess`, `-bug-fix`, `-bug-test`. 아이디어 평가 `/speckit-assess-intake`, `-research`, `-define`, `-shape`, `-decide`.
- **설치**: Python 3.11+, uv, 지원 에이전트 필요. `uv tool install specify-cli` → `specify init my-project --integration copilot`. Windows 기본은 PowerShell 7+ 스크립트.
- **호출 형식 차이**: 에이전트별 표기(점·하이픈·`$`)는 [에이전트 통합](#agent-integrations)과 [스킬 모드 vs 명령 모드](#skills-mode-vs-commands-mode)에서 다룬다. 버전 번호는 README에 없어 릴리스 페이지·CHANGELOG로 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  C["constitution<br/>헌장"] --> S["specify<br/>spec.md"]
  S --> P["plan<br/>plan.md 등"]
  P --> T["tasks<br/>tasks.md"]
  T --> I["implement"]
  I --> V["converge"]
  V -->|"미수렴"| I
```
```mermaid
flowchart TD
  F["specs/브랜치명/"] --> F1["spec.md"]
  F --> F2["plan.md"]
  F --> F3["data-model.md · contracts/"]
  F --> F4["tasks.md"]
```

## 예시
사진 정리 앱을 만든다면 `/speckit-specify 날짜별 앨범이 있는 사진 정리 앱`, `/speckit-plan Vite와 바닐라 JS, SQLite`, `/speckit-tasks`, `/speckit-implement`, `/speckit-converge` 순서로 부른다(README 예시의 취지). 에이전트가 달라도 순서는 같다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Spec Kit 슬래시 명령 | SDD 단계를 에이전트 명령으로 노출 |
| [Spec Kit](#spec-kit) | 명령·템플릿을 묶은 도구 전체 |
| [수렴 점검](#speckit-converge) | 마지막 반복 점검 명령 |
| [헌장](#speckit-constitution) | 프로젝트 원칙 문서 |

## 더 읽을거리
- [github/spec-kit](https://github.com/github/spec-kit) — README의 명령 순서·설치(직접 읽음).
- [spec-driven.md (spec-kit)](https://raw.githubusercontent.com/github/spec-kit/main/spec-driven.md) — specify·plan·tasks의 산출물(직접 읽음).
