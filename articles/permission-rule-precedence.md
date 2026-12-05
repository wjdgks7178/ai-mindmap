# 권한 규칙 우선순위

> Claude Code의 권한 규칙은 **deny → ask → allow 순서로 평가하고, 먼저 맞는 규칙이 결과를 정한다.** 규칙이 얼마나 구체적인지는 순서를 바꾸지 못한다. 그래서 넓은 deny는 좁은 allow로 뚫을 수 없다.

## 쉽게 말하면
공항 보안 검색에서 "금지 물품 목록"이 먼저 적용되고, 그다음 "추가 검사 대상", 마지막에 "통과"가 적용된다고 하자. "액체류는 금지"가 있으면 "생수 한 병은 통과"라는 세부 예외가 있어도 금지가 이긴다. 예외를 두고 싶으면 금지 규칙 자체를 좁혀야 한다.

## 자세히
(출처: Claude Code 공식 문서 "Configure permissions"를 열어 확인, 2026-12-05. 버전·동작은 바뀔 수 있어 공식 문서 확인 권장.)
- **세 종류**: Allow(승인 없이 사용), Ask(확인 요청), Deny(사용 금지).
- **평가 순서**: deny → ask → allow. 첫 일치가 결과. 문서의 예: `Bash(aws *)` deny는 `Bash(aws s3 ls)` allow가 있어도 모든 일치 호출을 막는다. ask와 allow 사이도 같아서, 일치하는 ask 규칙은 더 구체적인 allow가 있어도 묻는다.
- **도구 이름 deny의 특별함**: `Bash`처럼 도구 이름만 deny하면 그 도구가 Claude의 컨텍스트에서 아예 사라져 보이지 않는다.
- **훅과의 관계**: PreToolUse 훅이 `"allow"`를 돌려줘도 deny·ask 규칙은 그대로 평가된다(deny는 막고 ask는 묻는다). 반대로 종료 코드 2로 막는 훅은 *권한 규칙 평가 전에* 호출을 멈춘다. 그래서 "Bash는 전부 허용하되 몇 개만 차단"하려면 `Bash`를 allow에 넣고 그 몇 개를 거부하는 PreToolUse 훅을 둔다.
- **예외 만들기**: deny/ask 패턴이 `!`로 시작하면 gitignore식 부정이다. `Read(*.env)` 다음에 `Read(!sample.env)`를 두면 `sample.env`만 빼고 막는다. `!` 규칙이 앞에 오면 효과가 없다.
- **조직 정책**: 관리형 설정의 deny는 사용자·프로젝트 설정으로 덮어쓰지 못한다. `permissions.disableBypassPermissionsMode`, `disableAutoMode`를 `"disable"`로 두어 모드 자체를 막을 수 있다.
- **보안 경계가 아님**: Bash 규칙은 Claude가 쓴 명령 텍스트에 맞춘다. 같은 프로그램을 다른 형태로 호출하면 안 걸릴 수 있어, deny/ask는 *완전한 보안 경계가 아니라* 보통의 호출 형태를 막는 장치다(문서 설명).

## 그림으로 보기
```mermaid
flowchart TD
  C["도구 호출"] --> D{"deny 규칙 일치?"}
  D -->|"예"| X["차단 (끝)"]
  D -->|"아니오"| A{"ask 규칙 일치?"}
  A -->|"예"| Q["사용자에게 확인"]
  A -->|"아니오"| W{"allow 규칙 일치?"}
  W -->|"예"| OK["실행"]
  W -->|"아니오"| M["현재 모드의 기본 동작"]
```
```mermaid
flowchart LR
  H["차단 훅 (exit 2)"] --> R["권한 규칙 평가"]
  R --> E["실행 또는 차단"]
```

## 예시
```json
{
  "permissions": {
    "deny":  ["Bash(aws *)", "Read(*.env)", "Read(!sample.env)"],
    "ask":   ["Bash(git push *)"],
    "allow": ["Bash(npm run test *)", "Bash(aws s3 ls)"]
  }
}
```
결과: `aws s3 ls`는 `aws *` deny에 먼저 걸려 막힌다(allow가 있어도). `git push`는 항상 묻고, `npm run test`는 바로 실행된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| deny 규칙 | 가장 먼저 평가, 어떤 allow도 못 뚫음 |
| ask 규칙 | allow보다 먼저, 항상 확인 |
| allow 규칙 | 승인 없이 실행(마지막 평가) |
| 차단 훅 | 규칙 평가 전에 호출을 멈춤 |
| [도구 권한 확인](#tool-permission-confirm) | 이 규칙들이 속한 큰 개념 |

## 더 읽을거리
- [Claude Code — Configure permissions](https://code.claude.com/docs/en/permissions) — 규칙 평가 순서, 훅과의 관계, 관리형 설정(열어 확인).
