# 컨텍스트에서 .env 제외

> AI 코딩 도구가 프로젝트를 읽을 때 `.env`(비밀 키가 든 설정 파일)를 **읽지 못하게 막아서**, 키가 대화 내용(컨텍스트)과 외부 모델 서버로 흘러가는 일을 막는 설정. Claude Code는 `permissions.deny`에 `Read(./.env)` 같은 규칙을 넣는 방식이다.

## 쉽게 말하면
새로 온 비서에게 사무실 열쇠 뭉치를 맡기면서 "금고 방은 열지 마세요"라고 미리 출입 제한을 걸어 두는 일이다. 비서가 착해도 실수로 금고 문서를 서류 더미에 섞어 읽을 수 있으니, 처음부터 못 열게 막아 둔다. AI에게 파일을 읽히면 그 내용이 대화에 들어가고 모델 서버로 전송된다는 점이 핵심이다.

## 자세히
(확인: Claude Code 공식 문서 "Settings files and precedence"와 "Security" 페이지를 직접 읽음, 2026-12-29. 다른 AI 코딩 도구의 방식은 확인하지 않았다.)
- **Claude Code 설정 예(문서 그대로)**: `~/.claude/settings.json`의 `permissions.deny`에 `"Read(./.env)"`와 `"Read(./.env.*)"`를 넣는다. 문서는 이 예를 "Claude Code가 `.env` 파일을 읽지 못하게 한다"는 설정으로 제시한다. 같은 파일의 `allow`에는 `Bash(npm run lint)` 같은 안전한 명령을 넣어 허용한다.
- **어느 파일에 둘까**: 개인용 `~/.claude/settings.json`(내 모든 프로젝트), 팀 공용 `.claude/settings.json`(저장소에 커밋, 동료도 적용), 개인 프로젝트용 `.claude/settings.local.json`. 문서에 따르면 `deny`와 `ask` 규칙은 **신뢰 확인 없이 바로 적용**되고, `allow` 규칙은 폴더 신뢰 후 적용된다.
- **한계(문서)**: 보안 문서는 작업 폴더 경계가 "권한 프롬프트일 뿐이라서, 사용자가 승인한 Bash 명령은 사용자 계정이 쓸 수 있는 곳 어디든 쓸 수 있다"고 밝힌다. OS 수준 제한은 샌드박스로 건다. 권한 문서("Configure permissions")에 따르면 `Read` 거부 규칙은 내장 파일 도구에 적용되고, Bash에서는 `cat`·`head`·`tail`처럼 분석 가능한 명령에만 적용된다. `grep -r`처럼 파일 이름을 안 쓰는 명령이나 스크립트가 직접 여는 경우는 읽힐 수 있다([permissions.deny 규칙](#claude-permissions-deny-rules)). 샌드박스를 함께 쓰는 것이 안전하다.
- **관련 습관**: 프롬프트에 키를 붙여 넣지 않고([프롬프트에 비밀 넣지 않기](#prompt-no-secrets)), 키가 든 `.env`는 `.gitignore`에 넣으며, 필요한 변수 이름만 `.env.example`에 둔다([.env.example 파일](#env-example-file)).
- **더 근본적 방법**: 비밀을 파일이 아닌 비밀 관리 서비스·런타임 주입으로 두면 AI가 읽을 파일 자체가 없다([배포별 설정 분리](#config-per-deploy)).
- **클라우드 세션 주의**: 클라우드 세션에서는 개인 `~/.claude/settings.json`과 `.claude/settings.local.json`을 읽지 않는다(문서). 팀 공용 `.claude/settings.json`을 커밋해 두어야 적용된다.

## 그림으로 보기
```mermaid
flowchart LR
  A["AI 도구가 프로젝트 파일 읽기"] --> R{"deny 규칙 Read(./.env)?"}
  R -->|"일치: 거부"| X["내용이 대화에 안 들어감"]
  R -->|"해당 없음"| O["파일 내용이 컨텍스트에 들어감"]
  O --> S["모델 서버로 전송"]
```
```mermaid
flowchart TD
  L1["1층: deny 규칙으로 Read 차단"] --> L2["2층: 샌드박스로 셸 접근 제한"]
  L2 --> L3["3층: 비밀을 파일이 아닌 비밀 관리로"]
```

## 예시
```json
{
  "permissions": {
    "allow": ["Bash(npm run lint)", "Bash(npm run test *)"],
    "deny": ["Read(./.env)", "Read(./.env.*)"]
  }
}
```
Claude Code 문서의 예시 구성이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| deny 규칙 | AI의 파일 읽기 자체를 거부 |
| `.gitignore` | git에 올라가지 않게(AI 읽기와는 별개) |
| `.env.example` | 이름만 공유(값 없음) |
| [프롬프트에 비밀 넣지 않기](#prompt-no-secrets) | 대화로 직접 보내는 경로 차단 |
| [프론트엔드 비밀 노출](#frontend-secret-exposure) | 배포물로 새는 경로 |

## 더 읽을거리
- [Claude Code: Settings files and precedence](https://code.claude.com/docs/en/settings) — deny 규칙 예시, 적용 범위(직접 읽음).
- [Claude Code: Security](https://code.claude.com/docs/en/security) — 권한 구조와 한계, 샌드박스(직접 읽음).
