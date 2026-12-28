# Claude Code의 명령·스킬 통합

> Claude Code에서 `.claude/commands/<이름>.md`(커스텀 명령)와 `.claude/skills/<이름>/SKILL.md`(스킬)는 **같은 `/이름` 명령을 만든다**. 둘은 하나의 체계로 합쳐졌고, 새로 만들 때는 스킬을 쓴다.

## 쉽게 말하면
예전에는 "단축키 메모"(명령)와 "참고 자료가 딸린 작업 설명서"(스킬)가 따로였는데, 이제 둘 다 같은 `/이름` 버튼에 연결된다. 메모만 있으면 명령 파일, 스크립트나 참고 문서까지 붙이려면 스킬 폴더를 쓴다.

## 자세히
Claude Code 공식 스킬 문서를 직접 읽었다.
- **동등한 배치**: `.claude/commands/deploy.md`와 `.claude/skills/deploy/SKILL.md`는 모두 `/deploy`. 기존 명령 파일은 계속 동작한다. 새 작업에는 스킬을 권장하는데 스크립트·참고 문서 같은 **보조 파일은 스킬만** 지원하기 때문이다. 명령을 스킬로 옮겨도 `/deploy`는 그대로 친다.
- **네임스페이스**: `commands/` 하위 폴더가 네임스페이스가 된다(`commands/frontend/component.md` → `/frontend:component`).
- **우선순위**: 같은 이름이면 스킬이 이긴다. 범위가 여럿이면 엔터프라이즈 > 개인 > 프로젝트. 개인·프로젝트 스킬이 `doctor` 같은 번들 스킬 이름을 대체할 수도 있다.
- **프런트매터**(명령 파일은 `name`·`paths`를 뺀 같은 필드): `description`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `context: fork`/`agent` 등.
- **호출 규칙**: 기본은 사용자도 Claude도 호출 가능. `disable-model-invocation: true`면 사용자만, `user-invocable: false`면 Claude만. 메시지 맨 앞의 `/deploy staging`은 바로 실행되고, 문장 중간의 `/deploy`는 이름만 허락으로 보고 Claude가 판단한다.
- **인자**: `$ARGUMENTS`(전체), `$ARGUMENTS[N]`·`$0`·`$1`(0부터), 이름 붙인 `$name`(`arguments` 선언). 자리표시자가 없으면 `ARGUMENTS: <값>`이 내용 끝에 붙는다. 여러 단어 값은 따옴표로 묶는다.
- **Spec Kit과의 관계**: Claude 통합은 `.claude/skills/speckit-<명령>/SKILL.md`로 설치되고 `/speckit-specify`로 부른다. 그래서 점 표기 문서와 이름이 달라지는 것이다([명령 표기 차이](#speckit-command-naming)).

## 그림으로 보기
```mermaid
flowchart LR
  C[".claude/commands/deploy.md"] --> S["/deploy"]
  K[".claude/skills/deploy/SKILL.md<br/>+ 스크립트·참고 문서"] --> S
  S --> R["같은 이름이면 스킬 우선"]
```

```mermaid
flowchart TB
  F["프런트매터"] --> A["기본<br/>사용자 O · Claude O"]
  F --> B["disable-model-invocation: true<br/>사용자 O · Claude X"]
  F --> D["user-invocable: false<br/>사용자 X · Claude O"]
```

## 예시
```yaml
---
name: migrate-component
description: Migrate a component between languages
arguments: [component, from, to]
---
Migrate the $component component from $from to $to.
```
`/migrate-component SearchBar JavaScript TypeScript`로 세 값이 순서대로 들어간다(공식 문서의 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| commands 파일 | 한 개 마크다운, 보조 파일 불가 |
| skills 폴더 | SKILL.md + 보조 파일 가능, 같은 이름이면 우선 |
| [모델 자동 호출 끄기](#speckit-no-model-invocation) | 위 호출 규칙을 Spec Kit이 쓰는 방식 |
| 서브에이전트 | 별도 컨텍스트에서 도는 에이전트. `context: fork`로 연결 |

## 더 읽을거리
- [Claude Code 스킬 문서](https://code.claude.com/docs/en/skills) — 직접 읽음(앞 10만 자).
- [Spec Kit: Claude Code 통합](https://github.github.io/spec-kit/integrations/claude.html) — 직접 읽음.
