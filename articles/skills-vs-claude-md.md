# 스킬과 CLAUDE.md 분담

> **CLAUDE.md는 매 세션 항상 로드되는 짧은 기본 지침**, **스킬은 필요할 때만 로드되는 작업별 절차서**다. 상시 필요한 것만 CLAUDE.md에, 특정 작업에만 필요한 것은 스킬로 옮겨 컨텍스트를 아끼고 준수율을 높인다.

## 쉽게 말하면
직원 수첩(CLAUDE.md)에는 "출입증은 목에 걸 것"처럼 매일 쓰는 것만 적고, "월말 결산 절차" 같은 건 서랍 속 절차서(스킬)에 넣어 두었다가 결산 때만 꺼낸다. 수첩이 두꺼우면 매일 짐이다.

## 자세히
(출처: Claude Code 공식 문서 "Manage costs effectively", "How Claude remembers your project"를 열어 확인, 2026-12-03.)
- **CLAUDE.md**: 세션 시작 때 컨텍스트에 로드된다. 상세한 워크플로(PR 리뷰, DB 마이그레이션) 지침이 들어 있으면 **무관한 작업 중에도 그 토큰이 상주**한다. 목표는 **200줄 미만, 필수만**.
- **스킬**: **호출될 때(또는 Claude가 관련 있다고 판단할 때)만** 로드된다. 평소엔 설명(description)만 컨텍스트에 있다. 전문 지침을 스킬로 옮기면 기본 컨텍스트가 작아진다. 또 스킬은 도메인 지식을 미리 줘서 에이전트가 파일을 뒤지며 토큰을 쓰지 않게 해 준다(예: "codebase-overview" 스킬).
- **경로 한정 규칙(`.claude/rules/` + `paths`)**: 특정 파일을 다룰 때만 로드되는 중간 단계. 규칙은 "매 세션 또는 맞는 파일을 열 때" 로드되고, 작업별 지침은 스킬을 쓰라고 문서가 안내한다.
- **분담 기준(실무 제안)**
  | 내용 | 둘 곳 |
  |---|---|
  | 빌드·테스트 명령, 코드 스타일, 금지 사항 | CLAUDE.md |
  | 특정 폴더·언어에만 해당하는 규칙 | `.claude/rules/`(paths) |
  | PR 리뷰·릴리스·마이그레이션 같은 절차 | 스킬 |
  | 반드시 막아야 할 것 | 훅·permissions.deny |
  | 사람만 실행해야 하는 절차 | 스킬 + [사람만 실행 옵션](#disable-model-invocation) |
- **주의**: 스킬로 옮기면 Claude가 "그 스킬을 쓸 때"를 알아야 한다 → description을 구체적으로 쓴다. `disable-model-invocation: true`면 설명도 컨텍스트에서 빠져 모델이 존재를 모른다.

## 그림으로 보기
```mermaid
flowchart LR
  C["CLAUDE.md<br/>매 세션 상시 로드"] --> CT["컨텍스트"]
  R["rules paths<br/>맞는 파일 열 때"] --> CT
  S["스킬<br/>호출 시 본문 로드"] --> CT
```
```mermaid
flowchart TD
  I["지침 하나"] --> Q1{"모든 작업에 필요?"}
  Q1 -->|"예"| A["CLAUDE.md"]
  Q1 -->|"특정 파일만"| B["경로 한정 규칙"]
  Q1 -->|"특정 작업만"| D["스킬"]
```

## 예시
- CLAUDE.md에 있던 40줄짜리 "릴리스 절차"를 `skills/release/SKILL.md`로 이동 → 평소 컨텍스트 약 40줄 절약, 릴리스 때만 `/release`로 로드.
- 교육 활동: 같은 지침을 CLAUDE.md에 둘 때와 스킬에 둘 때 `/context`로 사용량을 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CLAUDE.md | 상시 지침 |
| 스킬 | 필요 시 로드되는 절차서 |
| 훅 | 결정적 강제(지침 아님) |
| [지침 무시 진단](#instruction-drift) | 길거나 모순되면 준수율 하락 |
| [Claude Code 플러그인](#claude-code-plugins) | 스킬 등을 묶어 배포 |

## 더 읽을거리
- [Manage costs effectively](https://code.claude.com/docs/en/costs) — "Move instructions from CLAUDE.md to skills"(열어서 확인).
- [How Claude remembers your project](https://code.claude.com/docs/en/memory) — CLAUDE.md·rules·skills의 로드 방식(열어서 확인).
