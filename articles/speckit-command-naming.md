# 명령 표기 차이 (점·하이픈·$)

> Spec Kit 명령은 문서에서 `/speckit.specify`처럼 점(.)으로 쓰지만, **실제로 입력하는 형식은 에이전트와 설치 방식에 따라** `/speckit-specify`, `$speckit-specify`, `/skill:speckit-specify` 등으로 달라진다.

## 쉽게 말하면
같은 노래를 부르는 번호가 지역마다 다른 것과 같다. 한 곡(명령)에 대해 문서는 대표 번호(점 표기)를 적고, 각 에이전트는 자기 지역 번호(하이픈·$ 표기)를 쓴다. 번호를 잘못 누르면 "없는 명령"이라는 오류가 난다.

## 자세히
**주의**: 공식 integrations 참조 페이지는 검색에는 잡혔지만 이번에 열리지 않았다(404). 아래 에이전트별 표기는 검색 요약과 이슈 #5036(직접 읽음)에서 모은 것이니 공식 표를 확인한 뒤 쓴다.
- **문서 표기**: `/speckit.specify`, `/speckit.bug.assess` 같은 점 표기는 명령의 **정식 ID**를 보여 준다. 이슈 #5036은 점 표기를 `extension.yml`에 두되 README에는 정식 ID와 통합별 호출 형식을 구분해 적자고 제안했다.
- **스킬 방식 통합**: Claude Code와 Codex는 `speckit-bug-assess`처럼 하이픈 이름의 스킬을 설치하므로 README의 점 표기는 먹지 않는다(이슈 직접 확인).
- **에이전트별(검색 요약, 비공식 포함)**
  - Codex CLI: `$speckit-specify`(스킬 방식).
  - GitHub Copilot: 스킬이 기본이며 `/speckit-specify`. 한 글은 0.16.0부터 스킬 기본이라고 한다.
  - Claude Code: 스킬이 `.claude/skills`에 설치되고 `/speckit-specify`로 부른다는 2차 출처.
  - Gemini CLI: 한 가이드가 `/speckit.specify`를 적음.
  - Kimi Code: `/skill:speckit-*`.
  - 출처끼리 다른 부분(예: Cursor)이 있다.
- **스킬 방식 켜기(검색 요약)**: `specify init`에 `--integration-options="--skills"`를 줄 수 있다고 한다. 2차 출처라 최신 릴리스에서 확인 필요.
- **실무 요령**: 안 먹으면 에이전트에서 슬래시/`$`를 입력해 목록에 뜨는 이름을 본다. README 예시를 그대로 복붙하지 않는다.

## 그림으로 보기
```mermaid
flowchart TB
  ID["정식 ID<br/>speckit.specify"] --> D["문서·매니페스트<br/>/speckit.specify"]
  ID --> H["스킬 방식<br/>/speckit-specify"]
  ID --> C["Codex<br/>$speckit-specify"]
  ID --> K["일부 에이전트<br/>/skill:speckit-specify"]
```

```mermaid
flowchart LR
  E["명령이 안 먹음"] --> L["에이전트 명령 목록 확인"]
  L --> N["뜨는 이름으로 호출"]
```

## 예시
```text
문서:   /speckit.bug.assess slug=login-timeout
Claude Code·Copilot(스킬): /speckit-bug-assess slug=login-timeout
Codex:  $speckit-bug-assess slug=login-timeout
```
(위 형식은 2차 출처 기준이며 설치된 목록에서 최종 확인한다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 점 표기 | 문서·매니페스트의 정식 ID |
| 하이픈 표기 | 스킬 방식의 실제 호출 |
| `$` 표기 | Codex의 스킬 호출 접두 |
| [확장 명령](#speckit-extension-commands) | 이 표기 문제가 실제로 보고된 사례 |

## 더 읽을거리
- [Spec Kit 이슈 #5036](https://github.com/github/spec-kit/issues/5036) — 직접 읽음.
- [Supported AI Coding Agent Integrations](https://github.github.com/spec-kit/reference/integrations.html) — 검색에만 나타났고 열리지 않음.
- [Spec Kit with Claude, Codex, and Gemini (Medium)](https://ms3byoussef.medium.com/spec-kit-how-to-use-it-with-claude-codex-and-gemini-without-turning-your-project-into-3d4cdec2d7e1) — 검색 요약만 확인.
