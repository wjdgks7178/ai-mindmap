# 부정(!) 규칙으로 예외 만들기

> Claude Code의 `deny`·`ask` 경로 규칙에서 `!`로 시작하는 패턴은 **앞서 적은 규칙이 막은 경로 중 일부를 빼 주는** 예외다. 예: `deny: ["Read(*.env)", "Read(!sample.env)"]` → `sample.env`만 빼고 모든 `.env` 파일을 막는다.

## 쉽게 말하면
"사무실의 모든 서랍을 잠가라. 단, 공용 서랍은 제외"라고 쓰는 것과 같다. 먼저 넓게 막고 그다음 예외를 적는다. 순서가 중요해서, 예외를 먼저 쓰면 뺄 것이 아직 없다.

## 자세히
(Claude Code 공식 문서 "Permissions"의 경로 패턴 절을 직접 읽었다. 문서 마지막 205자는 읽지 못했다.)
- **경로 기준(문서)**: `//path`는 파일 시스템 루트 기준 절대 경로, `~/path`는 홈 기준, `/path`는 설정 출처 기준(프로젝트는 주 작업 디렉터리), `path`·`./path`는 현재 디렉터리 기준이다. `/Users/alice/file`은 절대 경로가 **아니다** — `//Users/alice/file`로 써야 한다.
- **깊이**: 파일 이름만 쓰면 어느 깊이든 매칭 — `Read(.env)`는 `Read(**/.env)`와 같다. `Edit(src/**)`는 allow 규칙이면 `<cwd>/src`만, deny·ask 규칙이면 어느 깊이의 `src`든 매칭한다.
- **부정 규칙(문서)**: `!`로 시작하는 deny·ask 패턴은 **앞에 적힌** `path`·`./path` 규칙이 매칭한 경로에서 자기가 매칭하는 경로를 **빼낸다.** 예: `"deny": ["Read(*.env)", "Read(!sample.env)"]` → `sample.env`를 제외한 모든 `.env` 차단. `!`가 맨 앞에 있으면 뺄 것이 없다.
- **한계(문서)**: ① 같은 설정 출처의 규칙에만 작용 ② `!` 패턴은 `/`, `~/`, `//`를 써도 현재 디렉터리 기준으로 해석 ③ **디렉터리 전체를 막은 규칙 안의 파일은 다시 열 수 없다**.
- **관련 동작(문서)**: `Read` deny는 같은 경로의 Edit, Write도 막는다(NotebookEdit는 제외).
- **주의(해석)**: gitignore에서 온 문법이지만 allow 규칙으로 deny를 뚫을 수는 없다. 예외는 `!` 안에서만 만든다([deny·ask·allow 정리](#deny-vs-ask-vs-allow)).

## 그림으로 보기
```mermaid
flowchart TD
  A["deny: Read *.env"] --> B["모든 .env 차단"]
  B --> C["deny: Read !sample.env"]
  C --> D["sample.env만 제외<br/>나머지 .env는 계속 차단"]
```
```mermaid
flowchart LR
  X["디렉터리 전체를 막은 규칙"] --> Y["그 안 파일은 ! 로도 못 엶"]
```

## 예시
```json
{ "permissions": { "deny": ["Read(*.env)", "Read(!sample.env)"] } }
```
- 비밀이 든 `.env`는 숨기고, 예시 `sample.env`는 AI가 읽도록 허용해 설정 형식을 알려 준다.
- 교육 활용: 파일 목록을 주고 규칙 순서를 바꿨을 때 어떤 파일이 막히는지 맞히는 퀴즈.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `!` 부정 | deny·ask에서 일부 경로를 빼 줌 |
| allow 규칙 | deny 예외를 만들지 못함 |
| `.gitignore` 부정 | 문법은 유사하나 Claude Code는 같은 출처·순서 제약 있음 |
| [권한 규칙 우선순위](#permission-rule-precedence) | 전체 평가 순서 |

## 더 읽을거리
- [Claude Code — Permissions](https://code.claude.com/docs/en/permissions) — 경로 패턴과 `!` 부정 규칙(직접 읽음).
