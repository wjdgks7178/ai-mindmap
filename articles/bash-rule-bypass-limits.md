# Bash 규칙의 우회 한계

> Claude Code의 `Bash(...)` 권한 규칙은 **명령 문자열을 보고 맞춰 보는 방식**이라서, 같은 일을 다른 모양으로 쓰면 피해 가는 경우가 있다. 그래서 중요한 차단은 규칙 하나가 아니라 **샌드박스 같은 OS 수준 제한과 함께** 건다.

## 쉽게 말하면
출입구에서 "빨간 모자 쓴 사람 출입 금지"라고 정하면, 모자를 벗거나 파란 모자를 쓴 같은 사람이 들어온다. 규칙이 "겉모습(명령 문자열)"을 보기 때문이다. 정말 막으려면 "그 방 자체의 문을 잠그는" 장치(샌드박스)가 필요하다.

## 자세히
(확인: Claude Code 공식 문서 "Configure permissions"의 "Bash rule limits" 부분을 직접 읽음. 2026-12-29 기준이며 버전에 따라 개선될 수 있다. 내가 직접 실행해 우회를 재현한 것은 아니다.)
- **전제**: 문서는 "권한 규칙은 모델이 아니라 Claude Code가 집행한다"고 설명한다. 집행은 명령 텍스트 분석에 기대므로 한계가 있다.
- **같은 프로그램의 다른 형태**: `Bash(curl *)` 규칙은 `/usr/bin/curl ...`이나 `sh -c 'curl ...'`을 막지 못한다. `Bash(git push *)`는 `git -C . push origin main`을 막지 못한다.
- **인자 패턴은 취약**: `Bash(curl http://github.com/*)`는 `curl -X GET http://github.com/...`, `curl https://github.com/...`, 리다이렉트, 변수를 쓴 `URL=http://github.com && curl $URL`를 모두 놓친다고 문서가 예로 든다.
- **복합 명령**: `&&`, `||`, `;`, `|`, `|&`, `&`, 줄바꿈으로 이어진 명령은 쪼개서 각각 검사한다. `Bash(safe-cmd *)` 허용이 `safe-cmd && other-cmd`를 허용하지는 않는다. deny·ask 규칙은 서브셸·명령 치환 안에도 적용된다.
- **래퍼 벗기기**: `timeout`, `time`, `nice`, `nohup`, `stdbuf`, `command`, `builtin`, 환경 변수 대입은 매칭 전에 제거한다. 그러나 `direnv exec`, `devbox run`, `npx`, `docker exec`는 벗기지 않으므로 `Bash(devbox run *)`는 `devbox run rm -rf .`도 맞춘다.
- **와일드카드 위치**: `*`는 하위 명령 뒤에 둔다. `Bash(git log *)`는 `git log`만, `Bash(git *)`는 모든 git 명령을 허용한다. 공백이 있는 `ls *`는 `ls`와 맞고 `lsof`와는 안 맞는다.
- **항상 확인이 뜨는 것**: `watch`, `setsid`, `find`의 `-exec`·`-delete`·`-fprint`는 접두 규칙이 있어도 Manual 모드에서 확인을 요구한다.
- **파일 읽기 규칙의 한계**: `Read` deny는 `grep -r pattern .`처럼 파일 이름을 안 쓰는 명령이나 스크립트가 직접 파일을 여는 경우를 막지 못한다([permissions.deny 규칙](#claude-permissions-deny-rules)).
- **대응(문서의 방향 + 해석)**: ① **샌드박스**로 명령과 자식 프로세스의 파일·네트워크 접근을 OS 수준에서 제한, ② 허용 목록은 짧고 구체적으로, ③ 위험한 명령은 deny와 샌드박스를 함께, ④ 비밀은 파일에 두지 않기.

## 그림으로 보기
```mermaid
flowchart LR
  R["규칙: Bash(curl *) deny"] --> A["curl ... : 차단"]
  R --> B["/usr/bin/curl ... : 통과할 수 있음"]
  R --> C["sh -c 'curl ...' : 통과할 수 있음"]
  B --> S["샌드박스: 네트워크를 OS에서 차단"]
  C --> S
```
```mermaid
flowchart TD
  T["문자열 규칙"] --> L["모양이 다르면 놓침"]
  O["OS 수준 샌드박스"] --> E["명령 모양과 무관하게 제한"]
  L --> U["둘을 함께 사용"]
  E --> U
```

## 예시
`Bash(git push *)`를 deny로 걸어 둬도 `git -C . push origin main`은 규칙에 안 맞을 수 있다. 푸시 권한 자체를 없애거나(자격 증명 미제공) 샌드박스로 네트워크를 막아 둬야 안전하다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 권한 규칙 | 명령 텍스트로 집행, 우회 가능 |
| 샌드박스 | OS 수준 제한, 명령 모양과 무관 |
| deny | 항상 먼저 평가 |
| [permissions.deny 규칙](#claude-permissions-deny-rules) | 규칙 문법·순서 전체 |
| [설정 파일 범위](#settings-scope-user-project-local) | 규칙을 두는 위치 |

## 더 읽을거리
- [Claude Code: Configure permissions](https://code.claude.com/docs/en/permissions) — Bash 규칙 한계와 샌드박스 상호작용(직접 읽음).
- [Claude Code: Security](https://code.claude.com/docs/en/security) — 권한 구조와 샌드박스 안내(직접 읽음).
