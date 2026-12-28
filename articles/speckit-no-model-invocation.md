# 모델 자동 호출 끄기

> Spec Kit을 Claude Code에 설치하면 명령이 스킬로 깔려 Claude가 알아서 부를 수 있다. `--integration-options="--no-model-invocation"`을 주면 핵심 명령 스킬이 **사용자가 `/speckit-<명령>`을 직접 칠 때만** 실행된다.

## 쉽게 말하면
식당의 모든 메뉴를 "점원이 알아서 추천해도 되는 목록"에 올려 두면, 점원이 엉뚱한 때 메뉴를 들이밀 수 있고 메뉴판도 길어진다. 이 옵션은 일부 메뉴를 "손님이 직접 주문할 때만" 나오게 바꾼다.

## 자세히
Spec Kit의 Claude 통합 문서와 이슈 #2654를 직접 읽었다.
- **배경(이슈 #2654)**: v0.8.4(PR #2099)부터 `specify init --ai claude`가 생성하는 모든 SKILL.md에 `disable-model-invocation: false`를 쓴다. 큰 모노레포에서는 spec-kit 스킬 11개가 Claude Code의 스킬 목록 예산을 넘겨 다른 스킬이 잘리고, `speckit-implement`·`speckit-tasks`·`speckit-plan` 같은 일반적인 설명이 엉뚱한 프롬프트에서 작동하기도 한다. 작성자는 번들 사본을 직접 `true`로 고쳤지만 `specify init`마다 되돌아갔다.
- **옵션**: 메인테이너가 최상위 플래그 대신 Claude 전용 **통합 옵션**으로 하자고 하여 `--integration-options="--no-model-invocation"` 형태가 됐다. 기본값은 모델 호출 가능을 유지한다.
- **효과(공식 통합 문서)**: 기본 상태에서는 스킬 설명이 스킬 목록 예산을 쓴다. 옵션을 주면 핵심 명령 스킬이 사용자 호출 전용이 되어 `/speckit-<명령>`을 칠 때만 돈다. **확장 스킬은 항상 모델 호출 가능**하다.
- **경고**: 확장의 필수 훅이 핵심 명령을 실행해야 한다면 쓰지 않는다. 모델이 그 훅을 못 돌린다.
- **유지·갱신**: `specify integration upgrade claude`는 저장된 옵션을 다시 적용한다. 업그레이드에 `--integration-options`를 주면 저장된 옵션 전체가 교체되니 유지할 옵션도 같이 적는다. 프리셋 동작이 기본값으로 되돌릴 수 있어 `specify integration upgrade claude --force`로 재적용하되 `--force`는 Spec Kit이 관리하는 파일의 로컬 수정을 덮어쓴다.
- **이슈 상태**: 이슈는 90일 비활동으로 stale 봇이 닫았고, 구현 PR #4919도 닫힌 상태로 보이나 병합 여부는 페이지에서 확인되지 않는다. 그래도 공식 통합 문서에는 옵션이 기술돼 있다.
- **관련 PR**: 이전에는 SKILL.md 렌더러가 내장 명령에 `disable-model-invocation: true`를 강제해 모델이 못 불렀고, PR #2103이 이를 고쳤다(검색 요약).

## 그림으로 보기
```mermaid
flowchart TB
  D["기본 설치"] --> M["모델이 스킬 호출 가능<br/>설명이 목록 예산 사용"]
  O["--no-model-invocation"] --> U["핵심 명령은 사용자 전용<br/>/speckit-명령 입력 시만"]
  O --> X["확장 스킬은 계속 모델 호출 가능"]
```

```mermaid
flowchart LR
  Q{"확장의 필수 훅이<br/>핵심 명령을 실행하나?"} -->|"예"| N["옵션 쓰지 않음"]
  Q -->|"아니오"| Y["옵션 사용 가능"]
```

## 예시
```bash
specify init my-project --integration claude --integration-options="--no-model-invocation"
# 이후 업그레이드할 때 옵션을 유지
specify integration upgrade claude --integration-options="--no-model-invocation"
```
(명령 형태는 공식 통합 문서 기준. 실제 실행은 하지 않았다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| disable-model-invocation: true | Claude가 자동으로 못 부름, 사용자는 가능 |
| user-invocable: false | 사용자 메뉴에서 숨김, Claude만 호출 |
| [Claude의 명령·스킬 통합](#claude-commands-skills-merge) | 이 필드가 정의되는 일반 규칙 |
| [명령 표기 차이](#speckit-command-naming) | 호출 이름 문제 |

## 더 읽을거리
- [Spec Kit: Claude Code 통합](https://github.github.io/spec-kit/integrations/claude.html) — 직접 읽음.
- [이슈 #2654](https://github.com/github/spec-kit/issues/2654) — 직접 읽음.
- [PR #2103](https://github.com/github/spec-kit/pull/2103) — 검색 요약만 확인.
