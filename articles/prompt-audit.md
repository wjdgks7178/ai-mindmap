# prompt-audit 점검

> Claude Code의 `/doctor prompt-audit`는 CLAUDE.md·규칙·스킬 등 지침 파일에서 낡은 지시, 존재하지 않는 파일·명령 참조, 서로 모순되는 내용을 찾아 보고서와 수정안을 내는 점검 기능이다.

## 쉽게 말하면
사내 규정집을 한 번 감수하는 것이다. 옛 제품 이름이 남았는지, 없어진 부서를 가리키는지, 두 조항이 서로 반대인지 찾아 목록으로 주고, 고칠지는 사람이 정한다.

## 자세히
(출처: Claude Code 메모리 문서("How Claude remembers your project")를 열어 확인, 2026-12-04. 요구 버전은 문서 기준.)
- **무엇을 찾나**: 이전 모델을 위해 쓴 지시, 존재하지 않는 파일·명령 참조, 서로 모순되는 파일.
- **결과**: 발견 사항과 수정 제안 보고서. 사용자가 적용을 요청하기 전까지 파일은 바뀌지 않는다.
- **기본 범위**: CLAUDE.md, CLAUDE.local.md, AGENTS.md, 그리고 `.claude/`와 `~/.claude/` 아래의 규칙·스킬·명령·서브에이전트·출력 스타일. 한 파일이나 디렉터리만 점검하려면 경로를 준다(`/doctor prompt-audit .claude/skills/deploy`).
- **의존성**: 번들 `/claude-api` 스킬로 실행되므로 `skillOverrides`나 `disableBundledSkills`로 그 스킬을 끄면 쓸 수 없다. Claude Code v2.1.283 이상 필요.
- **왜 필요한가**: 같은 문서가 "지시가 서로 모순되면 Claude가 임의로 하나를 고를 수 있다"고 경고한다([지침 충돌 해소](#instruction-conflict-resolution)). 길어진 파일은 준수율이 떨어진다([CLAUDE.md 200줄 권장](#claude-md-size-limit)).
- **운영 팁(제안)**: 모델을 바꾼 뒤, 큰 지침 개편 뒤, 분기마다 실행하고 수정안을 diff로 검토해 적용.

## 그림으로 보기
```mermaid
flowchart TD
  F["CLAUDE.md · rules · skills · subagents"] --> A["/doctor prompt-audit"]
  A --> R["보고서: 낡음 · 없는 참조 · 모순"]
  R --> H{"사용자가 적용 요청?"}
  H -->|"예"| E["수정 반영"]
  H -->|"아니오"| N["파일 변경 없음"]
```
```mermaid
flowchart LR
  D["지침 표류"] --> P["정기 prompt-audit"] --> C["정돈된 지침"]
```

## 예시
```text
/doctor prompt-audit
/doctor prompt-audit .claude/skills/deploy
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| prompt-audit | 지침 파일의 낡음·충돌 점검 |
| [CLAUDE.md 200줄 권장](#claude-md-size-limit) | 길이 관리 원칙 |
| [지침 충돌 해소](#instruction-conflict-resolution) | 충돌을 푸는 방법 |
| [검증 가능한 지침 문장](#verifiable-instructions) | 처음부터 잘 쓰는 법 |

## 더 읽을거리
- [How Claude remembers your project](https://code.claude.com/docs/en/memory) — Audit your instruction files(열어서 확인).
