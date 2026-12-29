# 스킬 본문 참조 형식 버그

> Spec Kit 확장의 명령 본문이 "다른 명령 호출"을 `/speckit.x.y`로 적어 둔 채 Codex 같은 스킬 기반 통합에 그대로 복사돼, 스킬 환경에서는 호출되지 않는 문제(spec-kit 이슈 #3451).

## 쉽게 말하면
회사 안내문에 "내선 `#123`으로 전화하세요"라고 적혀 있는데, 이 안내문이 `#`이 안 먹히는 지점(다른 건물)에 그대로 붙었다. 안내문 제목과 번호표는 그 건물 방식으로 바뀌었지만 본문 속 번호만 옛 표기라 아무도 연결이 안 된다.

## 자세히
(확인: 이슈 #3451, 토론 #3422 직접 읽음, 2026-12.)
- **증상**: Codex에서 확장 스킬이 `.agents/skills`에 설치됐다. 디렉터리 이름과 훅 참조는 하이픈 형태(`$speckit-memory-md-prepare-context`)인데, 본문의 `/speckit.memory-md.prepare-context`는 그대로다. 스킬 모드에서 이 슬래시 표기는 호출 가능한 명령이 아니어서 에이전트가 마크다운만 읽는 대체 경로로 빠진다.
- **원인**: `_register_extension_skills`는 `{SCRIPT}` 등 자리표시자 치환과 훅 이름 하이픈 처리만 한다. 본문 속 참조를 바꾸는 `_hyphenate_body_refs`는 **Cline 경로에만** 적용돼 있다.
- **제안된 수정(이슈 본문)**: ① 스킬 렌더링 경로에도 `_hyphenate_body_refs`를 적용해 `/speckit.x`를 통합의 호출 형식으로 정규화(`SkillsIntegration.build_command_invocation` 재사용). 그러면 기존 확장도 작성자 수정 없이 동작한다. ② 확장 작성 문서에 "명령 참조 이식성" 안내 추가.
- **임시 대응**: 유지보수자는 명령 간 참조를 **중립적으로 쓰거나 `__SPECKIT_COMMAND_*__` 토큰**을 쓰라고 했다. 토큰의 정확한 문법은 이슈 본문이 정의하지 않아 확인하지 못했다. 사용자 쪽 우회는 `$speckit-x-y`를 직접 부르는 것.
- **교훈**: 하나의 본문을 여러 호출 형식에 재사용하면 "본문 속 참조"가 가장 늦게 깨진다.

## 그림으로 보기
```mermaid
flowchart TD
  B["확장 본문<br/>/speckit.x.y 참조"] --> R["스킬 렌더링"]
  R --> D["디렉터리명: 하이픈 변환됨"]
  R --> H["훅 참조: 하이픈 변환됨"]
  R --> T["본문 참조: 그대로 (버그)"]
  T --> X["에이전트: 호출 실패, 마크다운만 읽음"]
```
```mermaid
flowchart LR
  F["수정안: _hyphenate_body_refs를 스킬 경로에도"] --> OK["$speckit-x-y 로 정규화"]
```

## 예시
Codex에서 확장 스킬이 "다음으로 `/speckit.memory-md.prepare-context`를 실행하라"고 안내한다. 에이전트가 이 명령을 찾지 못하면 직접 `$speckit-memory-md-prepare-context`를 입력해 호출한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 본문 참조 버그 | 본문 안의 문자열이 안 바뀜 |
| 디렉터리·훅 이름 | 이미 하이픈으로 바뀜 |
| [통합이 형식을 렌더링한다](#speckit-integration-renders-format) | 이 버그가 생기는 구조 |
| [스킬 모드 vs 명령 모드](#skills-mode-vs-commands-mode) | 호출 표기가 갈리는 이유 |

## 더 읽을거리
- [spec-kit 이슈 #3451](https://github.com/github/spec-kit/issues/3451) — 버그 서술과 제안 수정(직접 읽음).
- [토론 #3422](https://github.com/github/spec-kit/discussions/3422) — 유지보수자의 "spec-kit 버그" 진단과 임시 대응(직접 읽음).
