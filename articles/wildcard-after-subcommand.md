# 와일드카드는 하위 명령 뒤에

> Claude Code의 `Bash(...)` 권한 규칙에서 `*`(와일드카드)는 **하위 명령 뒤**에 둔다. `Bash(git log *)`는 `git log` 계열만, `Bash(git *)`는 **모든 git 명령**을 허용한다. `*`의 위치가 허용 범위를 크게 바꾼다.

## 쉽게 말하면
"3층 출입 허용"과 "건물 전체 출입 허용"은 한 글자 차이로 범위가 달라진다. 규칙에서 `git *`는 건물 전체 출입증이고 `git log *`는 3층 출입증이다. 편해서 넓게 쓰면 `git push --force` 같은 위험한 명령까지 통과한다.

## 자세히
(확인: Claude Code 공식 문서 "Configure permissions"의 Bash 규칙 부분을 직접 읽음. 2026-12-29 기준.)
- **원칙(문서)**: "`*`를 하위 명령 뒤에 둔다." `Bash(git log *)`는 `git log` 명령만 허용하고, `Bash(git *)`는 **모든 git 명령**을 허용한다.
- **공백의 의미**: 끝의 공백 + `*`는 인자 없는 명령 자신도 맞춘다. `Bash(ls *)`는 `ls`와 맞지만 `lsof`와는 맞지 않는다(공백이 없으면 `ls*`처럼 더 넓게 맞을 수 있다는 것을 문서가 구분해 안내한다).
- **허용 규칙은 좁게(해석)**: `Bash(npm run test *)`처럼 하위 명령까지 적고 그 뒤에만 `*`를 둔다. `Bash(npm *)`는 `npm publish`도 포함한다.
- **복합 명령과의 관계**: 문서에 따르면 `Bash(safe-cmd *)`는 `safe-cmd && other-cmd`를 허용하지 않는다. 명령을 `&&`, `;`, `|` 등으로 쪼개 각각 검사하기 때문이다([Bash 규칙의 우회 한계](#bash-rule-bypass-limits)).
- **deny에서는 넓게(해석)**: 위험한 명령 차단(deny)은 하위 명령 단위로 `Bash(git push *)`처럼 적는다. 다만 `git -C . push`처럼 모양이 다르면 놓칠 수 있어 샌드박스와 함께 쓴다.
- **점검 습관**: 허용 목록에 `Bash(* *)`, `Bash(git *)`, `Bash(npm *)` 같은 넓은 규칙이 있는지 정기적으로 `/permissions`로 훑는다(보안 문서가 권한 설정을 정기적으로 점검하라고 안내).

## 그림으로 보기
```mermaid
flowchart LR
  R1["Bash(git log *)"] --> A1["git log, git log --oneline 허용"]
  R2["Bash(git *)"] --> A2["git log, git push, git reset --hard ... 전부 허용"]
```
```mermaid
flowchart TD
  P["허용 규칙 작성"] --> Q{"하위 명령까지 구체적으로 적었나?"}
  Q -->|"예"| S["범위가 좁아 안전"]
  Q -->|"아니오: git * 같은 넓은 규칙"| W["위험한 하위 명령까지 허용"]
```

## 예시
```json
{
  "permissions": {
    "allow": ["Bash(git log *)", "Bash(git status)", "Bash(npm run test *)"],
    "deny":  ["Bash(git push *)"]
  }
}
```
로그·상태·테스트만 허용하고 푸시는 막는다. `Bash(git *)`로 쓰면 `git push --force`도 허용 범위에 든다(단, deny가 먼저 평가되므로 위 deny가 있으면 막힌다).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `Bash(git log *)` | git log 계열만 |
| `Bash(git *)` | 모든 git 명령 |
| `Bash(ls *)` | `ls`와 맞고 `lsof`와는 안 맞음 |
| [deny → ask → allow 순서](#deny-ask-allow-order) | 규칙이 충돌할 때 결정 순서 |
| [Bash 규칙의 우회 한계](#bash-rule-bypass-limits) | 규칙이 놓치는 형태 |

## 더 읽을거리
- [Claude Code: Configure permissions](https://code.claude.com/docs/en/permissions) — Bash 규칙의 와일드카드 설명(직접 읽음).
- [Claude Code: Security](https://code.claude.com/docs/en/security) — `/permissions`로 권한 설정을 점검하라는 안내(직접 읽음).
