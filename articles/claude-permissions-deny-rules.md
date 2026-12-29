# permissions.deny 규칙

> Claude Code의 설정 파일에서 `permissions.deny`에 **`Tool(지정자)` 형태의 규칙**을 넣어 AI가 특정 파일 읽기·명령 실행·접속을 못 하게 막는 방법. 평가 순서는 **deny → ask → allow**이고 먼저 맞는 규칙이 결과를 정한다. deny는 어느 설정 범위에서 와도 이긴다.

## 쉽게 말하면
회사 출입 규정에서 "출입 금지 구역" 목록(deny)이 "손님 허용" 목록(allow)보다 항상 우선하는 것과 같다. 허용 목록에 있어도 금지 목록에 걸리면 못 들어간다. 다만 금지 목록은 문 앞의 경비원 규칙일 뿐이라, 창문(다른 우회 경로)까지 모두 막는지는 따로 확인해야 한다.

## 자세히
(확인: Claude Code 공식 문서 "Configure permissions"를 직접 읽음(앞 100,000자). 2026-12-29 기준이며 규칙 문법은 버전에 따라 바뀔 수 있다.)
- **문법**: `Tool` 또는 `Tool(지정자)`. 예: `Bash(npm run build)`, `Read(./.env)`, `WebFetch(domain:example.com)`. 도구 이름만 쓰면 그 도구의 모든 사용을 가리킨다.
- **평가 순서**: "deny, 그다음 ask, 그다음 allow. 이 순서에서 처음 맞는 규칙이 결과를 정하며 규칙의 구체성은 순서를 바꾸지 않는다." 그래서 넓은 deny `Bash(aws *)`는 더 좁은 allow `Bash(aws s3 ls)`가 있어도 막는다. **allow로 deny의 예외를 만들 수 없다.** 사용자 수준 deny는 프로젝트 수준 allow를 막는다. PreToolUse 훅도 deny를 뒤집지 못한다.
- **Read·Edit 경로 패턴(gitignore 문법)**: `//경로`는 파일시스템 루트 기준 절대 경로, `~/경로`는 홈 기준, `/경로`는 **설정 원본 기준**(프로젝트 설정이면 작업 폴더 기준), `경로`·`./경로`는 현재 디렉터리 기준. 주의: `/Users/alice/file`은 절대 경로가 아니다. 절대 경로는 `//Users/alice/file`이다.
- **예시**: `Read(.env)`와 `Read(**/.env)`는 같고 어느 깊이의 `.env`든 맞는다. 부정 규칙 `Read(*.env)` 뒤에 `Read(!sample.env)`를 두면 `sample.env`만 제외하고 막는다(같은 설정 파일에서만 유효).
- **Read deny가 Bash에도 적용되나**: **일부만.** Read·Edit 규칙은 기본적으로 내장 파일 도구에 적용되고, Bash에서는 Claude Code가 분석할 수 있는 명령(`cat`, `head`, `tail`, `sed`, `tee` 등과 리다이렉션 대상)에도 적용된다. 하지만 `grep -r pattern .`처럼 파일 이름을 안 쓰고 읽는 명령이나 Python·Node 스크립트가 직접 파일을 여는 경우는 읽을 수 있다. 또 MCP 서버가 직접 여는 파일에는 적용되지 않는다(문서 경고).
- **Bash 규칙의 한계**: 와일드카드는 하위 명령 뒤에(`Bash(git log *)`가 `git log`만 허용). 복합 명령(`&&`, `;`, `|`)은 쪼개서 검사. `timeout`, `time`, `nice` 같은 래퍼는 벗겨내고 매칭하지만 `npx`, `docker exec` 등은 벗기지 않는다. `Bash(curl *)`는 `/usr/bin/curl`이나 `sh -c 'curl ...'`을 막지 못한다. 인자 패턴(`curl http://github.com/*`)은 우회하기 쉽다. "권한 규칙은 모델이 아니라 Claude Code가 집행한다."
- **샌드박스와 함께**: 권한은 어떤 도구가 어떤 파일·도메인에 닿는지를, **샌드박스**는 Bash 등 명령과 자식 프로세스에 OS 수준의 파일·네트워크 제한을 건다. 문서는 어느 쪽도 단독으로 완전한 경계가 아니라고 안내한다. 텍스트에 의존하지 않는 네트워크 차단은 샌드박스를 가리킨다.
- **실무(해석)**: 비밀 파일은 deny와 샌드박스를 함께 쓰고, 비밀을 아예 파일에 두지 않는 구조(런타임 주입)가 더 안전하다([컨텍스트에서 .env 제외](#context-ignore-env)).

## 그림으로 보기
```mermaid
flowchart TD
  R["도구 호출"] --> D{"deny 규칙에 맞나?"}
  D -->|"예"| X["차단"]
  D -->|"아니오"| A{"ask 규칙에 맞나?"}
  A -->|"예"| Q["사용자에게 확인"]
  A -->|"아니오"| L{"allow 규칙에 맞나?"}
  L -->|"예"| O["허용"]
  L -->|"아니오"| M["모드 기본 동작: 보통 확인"]
```
```mermaid
flowchart LR
  P["Read(./.env) deny"] --> T["내장 파일 도구: 차단"]
  P --> B["Bash cat .env: 분석되면 차단"]
  P --> G["grep -r . / 스크립트가 직접 열기: 읽힐 수 있음"]
```

## 예시
```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)"],
    "deny": ["Read(./.env)", "Read(./.env.*)", "Bash(git push *)"]
  }
}
```
`allow`에 `Bash(git push origin main)`을 더해도 위 deny가 먼저 맞아 푸시는 막힌다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| deny | 항상 먼저 평가, 어떤 allow도 못 뒤집음 |
| ask | 맞으면 확인을 요구 |
| allow | 확인 없이 허용(deny·ask에 안 걸릴 때) |
| 샌드박스 | OS 수준 제한, 권한 규칙과 병용 |
| [설정 파일 범위](#settings-scope-user-project-local) | 규칙을 어느 파일에 둘지 |

## 더 읽을거리
- [Claude Code: Configure permissions](https://code.claude.com/docs/en/permissions) — 규칙 문법·평가 순서·경로 패턴·Bash 한계(직접 읽음).
- [Claude Code: Settings files and precedence](https://code.claude.com/docs/en/settings) — 규칙을 두는 설정 파일(직접 읽음).
