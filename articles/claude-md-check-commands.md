# CLAUDE.md의 검사 명령

> CLAUDE.md에 이 프로젝트의 테스트·린트·타입체크·빌드 명령을 한 줄씩 정확히 적어 두는 것. 에이전트가 변경 뒤 스스로 검증을 돌리고 실패 신호를 보고 고칠 수 있게 하는 가장 값싼 장치다.

## 쉽게 말하면
신입에게 "코드를 낸 뒤에는 이 세 가지 점검표를 돌려 봐"라며 점검표 명령을 적어 주는 것이다. 어떤 명령으로 점검하는지 모르면 신입은 점검을 건너뛰거나 엉뚱한 명령을 시도한다.

## 자세히
(출처: Claude Code 메모리 문서("How Claude remembers your project")를 열어 확인, 2026-12-04. 명령 목록의 형태는 이 문서의 작성 원칙에서 이끈 제안이다.)
- **문서의 작성 원칙**: 지시는 검증할 수 있을 만큼 구체적으로 쓴다. 문서의 예시가 "`Run npm test before committing` — `Test your changes` 대신". 문서는 `/init`이 코드베이스를 분석해 **빌드 명령, 테스트 지침, 프로젝트 규칙**을 담은 CLAUDE.md를 만들어 준다고도 설명한다([검증 가능한 지침 문장](#verifiable-instructions)).
- **적을 것(제안)**: ① 설치 `npm ci` ② 전체 테스트 `npm test` ③ 단일 테스트 실행 방법 ④ 린트 `npm run lint` ⑤ 타입체크 `npm run typecheck` ⑥ 빌드 `npm run build`. 각 줄에 "언제 돌리는지"(커밋 전, 파일 수정 후)를 붙인다.
- **효과**: 에이전트가 변경 후 검증을 자동으로 돌리고, 린터·타입체커 출력을 신호로 삼아 스스로 고친다([린터·타입체커 신호](#linter-typechecker-signal)). 검증 대상이 명확해 반복 시행착오가 줄어든다.
- **주의**: CLAUDE.md는 강제가 아닌 맥락이므로 "반드시" 돌아야 하는 검사는 CI의 필수 상태 검사로도 둔다([필수 상태 검사](#required-status-checks)). 파일이 길어지면 준수율이 떨어지니 200줄 안쪽을 유지한다([CLAUDE.md 200줄 권장](#claude-md-size-limit)).
- **함정**: 명령이 낡아 실패하면 에이전트가 혼란스러워한다 → 정기 점검([prompt-audit 점검](#prompt-audit))으로 없는 명령 참조를 찾는다. 테스트가 너무 느리면 에이전트가 건너뛰므로 빠른 부분집합 명령을 함께 적는다.
- **편법 방어**: 검사 통과만 목표로 삼으면 테스트 조작이 생길 수 있다([테스트 파일 보호](#test-file-protection), [일반 해법 요구 프롬프트](#general-solution-prompt)).

## 그림으로 보기
```mermaid
flowchart TD
  C["코드 수정"] --> R["CLAUDE.md의 검사 명령 실행: test · lint · typecheck"]
  R --> S{"통과?"}
  S -->|"실패"| F["출력 신호를 읽고 수정"]
  F --> C
  S -->|"통과"| D["커밋"]
```
```mermaid
flowchart LR
  M["모호: 변경을 테스트해라"] --> X["건너뜀·엉뚱한 명령"]
  V["구체: 커밋 전 npm test, lint, typecheck"] --> OK["일관된 검증"]
```

## 예시
```markdown
## 검사 명령 (수정 후 항상 실행)
- 설치: `npm ci`
- 빠른 테스트: `npm test -- --changed`   (전체: `npm test`)
- 린트: `npm run lint`
- 타입체크: `npm run typecheck`
커밋 전에 위 세 검사가 모두 통과해야 한다. 실패하면 커밋하지 말고 원인을 고쳐라.
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CLAUDE.md 검사 명령 | 에이전트에게 검증 방법을 알림 |
| [필수 상태 검사](#required-status-checks) | CI가 병합 전에 강제 |
| [린터·타입체커 신호](#linter-typechecker-signal) | 검사 결과를 루프의 신호로 사용 |
| [검증 가능한 지침 문장](#verifiable-instructions) | 지침을 구체적으로 쓰는 원칙 |

## 더 읽을거리
- [How Claude remembers your project](https://code.claude.com/docs/en/memory) — Write effective instructions, /init(열어서 확인).
