# 통합이 형식을 렌더링한다

> Spec Kit 확장은 매니페스트에 명령을 "무엇을 하는지"만 적고, 그 명령이 슬래시 명령 파일이 될지 스킬(`SKILL.md`)이 될지는 **활성화된 통합(integration)이 전부 정해서 만들어 준다**는 설계다.

## 쉽게 말하면
작가가 원고(명령 본문)를 한 벌만 쓰면, 출판사(통합)가 종이책·전자책·오디오북 중 자기 매체에 맞게 찍어 낸다. 작가가 매체마다 따로 원고를 쓰지 않는다. Spec Kit에서도 확장 작성자는 명령을 한 번만 적고, Codex 통합이면 스킬로, 슬래시 명령 통합이면 명령 파일로 설치된다.

## 자세히
(확인: spec-kit 토론 #3422의 유지보수자 답변과 검색으로 확인한 PR·이슈 요약, 2026-12. 공식 통합 문서 페이지는 열리지 않았다.)
- **입력**: 확장은 `extension.yml`의 `provides: commands:` 아래에 `name`과 `file`을 나열한다. 예: `name: speckit.memory-md.prepare-context`, `file: commands/speckit.memory-md.prepare-context.md`. 어떤 명령을 스킬로 할지 같은 지정은 매니페스트에 없다.
- **출력은 통합이 결정**: Codex(스킬 기반)는 `.agents/skills/speckit-<이름>/SKILL.md`를 만들고 `$speckit-<이름>`으로 부른다. 점(`.`)은 하이픈이 된다(`speckit.memory-md.prepare-context` → `$speckit-memory-md-prepare-context`). 슬래시 명령 통합은 `/speckit.foo` 형태 파일을 만든다. Junie처럼 명령 파일 에이전트는 `.junie/commands/speckit-demo-hello.md` 같은 평평한 파일이다(검색 요약).
- **본문은 거의 그대로 복사**: 유지보수자 설명으로는 `{SCRIPT}`·`{ARGS}`·`__AGENT__`·프로젝트 경로만 치환하고 나머지는 verbatim이다. 이 때문에 본문 속 `/speckit.x.y` 참조가 스킬 환경에서 어긋나는 틈이 생긴다(→ [스킬 본문 참조 형식 버그](#speckit-skill-reference-bug)).
- **에이전트별 설계 원칙**: 유지보수자는 에이전트마다 템플릿을 따로 두는 방식은 "유지 불가능"이라 했고, 모델이 `/명령`을 `$스킬`로 알아서 번역해 주길 기대하지 말라고 했다.
- **관련 수정 흐름(검색 요약)**: PR #3599는 확장 스킬 렌더링이 활성 에이전트에만 묶여 있어 보조 에이전트가 SKILL.md 대신 명령 파일을 받던 문제를 대상 에이전트별로 고쳤다. PR #4964는 `extension info`가 활성 에이전트가 등록한 이름대로 보이도록 했다. generic 통합은 `--skills` 옵션으로 `speckit-<이름>/SKILL.md` 디렉터리를 만든다.

## 그림으로 보기
```mermaid
flowchart LR
  A["확장 매니페스트<br/>명령 이름·파일"] --> R{"활성 통합이 렌더링"}
  R -->|"스킬 기반 (Codex)"| S[".agents/skills/speckit-x/SKILL.md"]
  R -->|"명령 기반"| C["명령 파일 /speckit.x"]
  S --> U1["호출: $speckit-x"]
  C --> U2["호출: /speckit.x"]
```
```mermaid
sequenceDiagram
  participant E as 확장 작성자
  participant M as ExtensionManager
  participant I as 통합
  E->>M: 명령 본문 한 벌
  M->>I: 본문 + 치환값 SCRIPT ARGS
  I-->>M: 자기 형식으로 파일 생성
```

## 예시
확장 작성자가 `speckit.memory-md.prepare-context` 명령을 하나 만들었다. Codex 사용자의 저장소에는 `.agents/skills/speckit-memory-md-prepare-context/SKILL.md`가, 슬래시 명령 에이전트 사용자에게는 같은 이름의 명령 파일이 생긴다. 두 사람 모두 확장 코드는 동일하다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 매니페스트 | 무엇을 제공하는지 선언(형식 지정 없음) |
| 통합 | 형식·경로·호출 표기를 결정하고 렌더링 |
| [스킬 모드 vs 명령 모드](#skills-mode-vs-commands-mode) | 렌더링 결과로 나뉘는 두 갈래 |
| [에이전트 통합](#agent-integrations) | 이 렌더링을 맡는 계층 전체 |

## 더 읽을거리
- [Confusion with codex-cli on commands vs skills (토론 #3422)](https://github.com/github/spec-kit/discussions/3422) — 매니페스트·렌더링 구조에 대한 유지보수자 답변(직접 읽음).
- [PR #3599: render extension skills for target agent](https://github.com/github/spec-kit/pull/3599) — 대상 에이전트별 렌더링 수정(검색 결과 요약으로 확인).
- [PR #4964: list commands the way the active agent registers them](https://github.com/github/spec-kit/pull/4964) — 이름 표시 문제(검색 결과 요약으로 확인).
