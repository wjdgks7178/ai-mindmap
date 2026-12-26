# 스킬 모드 vs 명령 모드

> Spec Kit이 에이전트에 절차를 설치하는 두 가지 방식. 슬래시 명령 프롬프트 파일(명령 모드)로 넣거나, 에이전트의 스킬 정의(`SKILL.md`)로 넣는다(스킬 모드). 어느 쪽이 되느냐는 명령별 선택이 아니라 **통합(integration)**이 정한다.

## 쉽게 말하면
같은 레시피를 두 가지 형태로 줄 수 있다. 하나는 주방 벽에 붙이는 "순서 카드"(명령), 다른 하나는 요리사 수첩에 끼우는 "레시피 폴더"(스킬)다. 요리사(에이전트)가 어떤 형식을 읽는지에 따라 카드가 정해지고, 호출하는 말투도 달라진다(`/speckit.specify` vs `$speckit-specify`).

## 자세히
(확인: spec-kit GitHub 토론 #3422(유지보수자 답변 직접 읽음), 검색으로 확인한 서드파티 블로그 요약, 2026-12. 공식 통합 문서는 열지 못했고 기본 모드 서술은 출처 간 충돌이 있다.)
- **결정 주체(공식 토론)**: 명령마다 스킬/명령을 고르는 결정은 **없다**. 확장은 매니페스트에 명령을 나열하고, 활성화된 **통합이 모든 명령을 자기 고유 형식으로 렌더링**한다. 예: Codex는 스킬 기반이라 명령이 `.agents/skills`의 `$speckit-<이름>` 스킬로 설치된다. `/speckit.foo` 형태는 슬래시 명령 통합의 것이다.
- **알려진 버그(2026-12 토론)**: 스킬 디렉터리명과 훅 참조는 하이픈 표기인데 본문 속 `/speckit.memory-md.prepare-context` 같은 참조는 그대로 복사돼 Codex에서 실패한다. 유지보수자는 spec-kit 버그라고 진단했고 변환 도우미가 Cline 경로에만 적용돼 있다고 했다. 추적 이슈 #3451. 임시 대응: 명령 간 참조를 중립적으로 쓰거나 `__SPECKIT_COMMAND_*__` 토큰을 쓴다.
- **레이아웃(서드파티 블로그·검색 요약, 공식 확인 필요)**: Claude Code는 `.claude/skills/speckit-<명령>/SKILL.md`로 스킬 기반이라는 서술이 여럿, Codex는 `.agents/skills/speckit-<이름>/SKILL.md`이며 `specify init my-project --integration codex --integration-options="--skills"` 같은 옵션 서술이 있다. 일부 글은 표준 초기화가 `.claude/commands/` 같은 슬래시 명령 파일을 설치하고 스킬 모드는 `$speckit-` 접두를 쓴다고 해서 서로 충돌한다. 예전 레이아웃(`.claude/commands/`, `.codex/prompts/`, `.opencode/command/`)은 의도적으로 유지하지 않는다는 서술도 있다.
- **Claude Code 쪽 사정**: Claude Code는 명령과 스킬을 합쳐서 `.claude/commands/x.md`와 `.claude/skills/x/SKILL.md`가 모두 `/x` 명령이 된다(검색 요약). Claude용 Spec Kit 스킬은 기본적으로 모델이 스스로 호출할 수 있고 `--integration-options="--no-model-invocation"`을 주면 입력할 때만 실행된다는 서술이 있다.
- **실무 규칙(해석)**: 설치 뒤 `specify integration list`와 실제 생성된 파일 위치를 확인하고, 자기 에이전트의 호출 형식을 그 파일 이름에서 읽는다.

## 그림으로 보기
```mermaid
flowchart TD
  M["확장 매니페스트: 명령 목록"] --> I{"활성 통합"}
  I -->|"슬래시 명령 통합"| C["명령 파일 /speckit.명령"]
  I -->|"스킬 통합(Codex 등)"| S["SKILL.md $speckit-명령"]
```
```mermaid
flowchart LR
  D["디렉터리 .agents/skills/speckit-plan/"] --> F["SKILL.md"]
  F --> U["사용자: $speckit-plan"]
```

## 예시
Codex에서 확장을 설치한 뒤 스킬이 `.agents/skills`에 생겼는데 본문이 `/speckit.x.y`를 안내해 따라 했더니 실패했다면, 형식 불일치 버그(#3451)다. `$speckit-x-y`로 직접 부르거나 확장 문서의 중립 표기를 쓴다(토론 사례를 풀어 쓴 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 명령 모드 | 슬래시 명령 프롬프트 파일, `/speckit.*` |
| 스킬 모드 | `SKILL.md` 기반, `$speckit-*` 또는 `/speckit-*` |
| [에이전트 통합](#agent-integrations) | 이 형식을 결정하는 계층 |
| [Spec Kit 슬래시 명령](#speckit-slash-commands) | 명령들의 의미와 순서 |

## 더 읽을거리
- [Confusion with codex-cli on commands vs skills (spec-kit 토론 #3422)](https://github.com/github/spec-kit/discussions/3422) — 통합이 형식을 결정한다는 공식 답변(직접 읽음).
- [Spec Kit: How to Use It with Claude, Codex, and Gemini (Medium)](https://ms3byoussef.medium.com/spec-kit-how-to-use-it-with-claude-codex-and-gemini-without-turning-your-project-into-3d4cdec2d7e1) — 서드파티 설명(검색 결과로 확인, 열지 못함).
