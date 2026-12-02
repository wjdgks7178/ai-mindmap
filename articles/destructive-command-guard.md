# 파괴적 명령 차단

> AI 에이전트가 `rm -rf`, `git reset --hard`, `git push --force` 같은 되돌리기 어려운 명령을 실행하지 못하도록 권한 규칙(deny)·훅·샌드박스로 막는 장치. 한 겹이 아니라 여러 겹으로 쌓는다.

## 쉽게 말하면
신입에게 회사 서버 열쇠를 줄 때, "삭제 버튼은 상사 승인 뒤에만"이라는 규칙을 둔다. 이름표(명령어 글자)만 보고 막는 경비원은 변장(다른 표기)을 놓칠 수 있으니, 출입문 자체를 잠그는 장치(샌드박스)와 같이 쓴다.

## 자세히
(Claude Code 권한 문서와 훅 가이드 직접 확인 2026-12. 다른 에이전트 도구도 비슷한 개념이 있으나 이번엔 확인하지 않았다. 설정 이름·버전은 바뀔 수 있으니 문서를 확인한다.)
- **1겹: deny 규칙**. `permissions.deny`에 `Bash(rm *)`, `Bash(git push *)` 같은 규칙을 둔다. 평가 순서는 deny → ask → allow, 첫 일치가 결정하며 넓은 deny는 더 구체적인 allow로도 뚫을 수 없다. 복합 명령(`cd /tmp && git clean -f`)이나 서브셸 안의 명령도 일치하면 deny·ask가 적용된다. `timeout`, `time`, `nice`, `nohup` 같은 래퍼는 벗기고 매칭한다.
- **함정(문서 표)**: Bash 규칙은 Claude가 쓴 **명령 글자**와 맞춘다. 그래서 `Bash(rm *)`은 `rm -rf build/`는 막지만 `/bin/rm -rf build/`나 `bash -c 'rm -rf build/'`는 안 막는다. `Bash(git push *)`도 `git -C . push origin main`을 놓친다. 문서는 deny·ask가 "보안 경계가 아니다"라고 직접 말한다. `devbox run` 같은 실행 래퍼는 안쪽 명령까지 허용될 수 있어 구체적 규칙을 쓰라고 한다.
- **2겹: PreToolUse 훅**. 도구 실행 직전에 스크립트가 명령 전문을 받아 검사하고, 종료 코드 2로 막거나 JSON으로 `"permissionDecision": "deny"`와 이유를 돌려준다. 이유가 에이전트에게 피드백으로 전달되어 다른 방법을 찾는다. 예: `rm -rf`가 든 명령 차단 스크립트. 훅은 병렬로 돌고 `deny`가 `ask`·`allow`보다 우선한다. 종료 코드 0은 "이의 없음"일 뿐 승인이 아니다.
- **3겹: 샌드박스**. 파일시스템·네트워크 제한을 명령 글자와 무관하게 강제한다. 문서는 확실히 막아야 하면 샌드박스를 함께 쓰라고 한다.
- **4겹: 되돌릴 수단**. [AI 수정 전 커밋](#commit-before-ai-edit)과 [reflog](#git-reflog-recovery), 보호 브랜치(원격에서 force push 금지), 최소 권한 토큰. 자동 승인 모드(`bypassPermissions`)는 격리된 컨테이너·VM에서만 쓰라는 경고가 문서에 있다.
- **막을 만한 목록(이 지도의 제안)**: `rm -rf`, `git reset --hard`, `git clean -f`, `git push --force`/`-f`, `git branch -D`, DB `DROP`/`TRUNCATE`, 클라우드 리소스 삭제, 비밀 파일 쓰기. 막는 대신 `ask`(승인 요청)로 두는 선택지도 있다.

## 그림으로 보기
```mermaid
flowchart LR
  C["에이전트의 명령"] --> D{"deny 규칙"}
  D -->|"일치"| X["차단"]
  D -->|"불일치"| H{"PreToolUse 훅"}
  H -->|"exit 2"| X
  H -->|"통과"| S["샌드박스 안에서 실행"]
```
```mermaid
flowchart TD
  A["Bash(rm *) 차단"] --> B["rm -rf build/ 차단됨"]
  A --> C["/bin/rm -rf, bash -c 'rm ...' 는 놓침"]
  C --> D["훅·샌드박스로 보강"]
```

## 예시
팀 저장소의 설정에 `git push *`와 `rm -rf *`를 deny로 두고, 훅 스크립트가 명령 문자열에서 `--force`, `reset --hard`를 찾으면 "이 저장소에서는 금지: 새 브랜치에서 작업하세요"라고 stderr로 알리며 종료 코드 2를 낸다. 에이전트는 그 이유를 읽고 안전한 방법으로 다시 시도한다(문서의 훅 구조를 응용한 구성, 가상).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| deny 규칙 | 명령 글자 기준, 변형에 약함 |
| PreToolUse 훅 | 전문을 코드로 검사, 맞춤 로직 |
| 샌드박스 | 환경 차원에서 파일·네트워크 제한 |
| [AI 수정 전 커밋](#commit-before-ai-edit) | 막지 못한 사고를 되돌리는 안전망 |

## 더 읽을거리
- [Configure permissions (Claude Code)](https://code.claude.com/docs/en/permissions) — 규칙 순서·Bash 규칙의 한계 표(직접 확인).
- [Hooks guide (Claude Code)](https://code.claude.com/docs/en/hooks-guide) — PreToolUse 차단·종료 코드 2·JSON 결정(직접 확인).
