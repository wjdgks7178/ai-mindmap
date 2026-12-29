# deny → ask → allow 평가 순서

> Claude Code는 권한 규칙을 **deny(거부) → ask(확인) → allow(허용) 순서로** 평가하고 **처음 맞는 규칙이 결과를 정한다.** 규칙이 얼마나 구체적인지는 순서를 바꾸지 않는다. 그래서 넓은 deny는 좁은 allow로 풀 수 없다.

## 쉽게 말하면
건물 출입 심사에서 경비원이 ① 출입 금지 명단, ② 담당자 확인이 필요한 명단, ③ 통과 명단 순서로 확인한다고 하자. 금지 명단에 이름이 있으면 통과 명단에 있어도 소용없다. "더 구체적인 허가증이 있다"는 이유로 금지를 푸는 일은 없다.

## 자세히
(확인: Claude Code 공식 문서 "Configure permissions"의 "Evaluation order" 부분을 직접 읽음. 2026-12-29 기준.)
- **순서(문서)**: "규칙은 deny, 그다음 ask, 그다음 allow 순서로 평가된다. 그 순서에서 처음 맞는 규칙이 결과를 정하며 규칙의 구체성은 순서를 바꾸지 않는다."
- **넓은 deny가 좁은 allow를 이긴다**: `Bash(aws *)`를 deny하면 더 좁은 `Bash(aws s3 ls)` allow가 있어도 막힌다. "allow 규칙으로 deny 규칙의 예외를 만들 수 없다."
- **ask는 더 구체적인 allow가 있어도 확인을 요구한다**: 맞는 ask 규칙이 있으면 더 구체적인 allow가 함께 맞아도 사용자에게 묻는다.
- **범위와 무관**: 어느 설정 범위에서 온 deny든 이긴다. 예를 들어 사용자 수준 deny는 프로젝트 수준 allow를 막는다([설정 파일 범위](#settings-scope-user-project-local)).
- **훅도 못 뒤집는다**: PreToolUse 훅이 `"allow"`를 반환해도 맞는 deny는 호출을 막고, 맞는 ask는 여전히 확인한다.
- **예외를 만들고 싶을 때(해석)**: deny를 좁게 쓰고(필요한 부분만 차단) 나머지를 allow로 둔다. 넓은 deny를 쓴 뒤 일부를 풀고 싶으면 deny 자체를 좁혀야 한다.
- **Read·Edit의 부정 규칙**: 같은 파일 안에서 `Read(*.env)` 다음에 `Read(!sample.env)`로 일부만 제외하는 방식은 파일 읽기 규칙에서만 쓰는 별도 기능이다(위치가 중요).

## 그림으로 보기
```mermaid
flowchart TD
  C["도구 호출"] --> D{"deny 맞음?"}
  D -->|"예"| B["차단 (끝)"]
  D -->|"아니오"| A{"ask 맞음?"}
  A -->|"예"| Q["확인 (끝)"]
  A -->|"아니오"| L{"allow 맞음?"}
  L -->|"예"| O["허용"]
  L -->|"아니오"| M["모드 기본 동작"]
```
```mermaid
flowchart LR
  X["deny: Bash(aws *)"] --> R["aws s3 ls도 차단"]
  Y["allow: Bash(aws s3 ls)"] -.->|"deny를 못 뒤집음"| R
```

## 예시
```json
{
  "permissions": {
    "deny": ["Bash(aws *)"],
    "allow": ["Bash(aws s3 ls)"]
  }
}
```
`aws s3 ls`도 막힌다. 읽기만 허용하려면 deny를 `Bash(aws s3 rm *)`처럼 좁게 쓰는 편이 낫다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| deny | 가장 먼저 평가, 어떤 allow도 못 뒤집음 |
| ask | deny 다음, 구체적 allow가 있어도 확인 |
| allow | 마지막, deny·ask에 안 걸릴 때만 |
| 구체성 | 순서에 영향 없음 |
| [permissions.deny 규칙](#claude-permissions-deny-rules) | 규칙 문법과 한계 |

## 더 읽을거리
- [Claude Code: Configure permissions](https://code.claude.com/docs/en/permissions) — Evaluation order(직접 읽음).
