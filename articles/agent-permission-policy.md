# 에이전트 권한 정책 문서

> 코딩·업무 에이전트가 **무엇을 자동으로 하고, 무엇은 물어보고, 무엇은 절대 못 하는지**를 규칙 목록(허용·확인·거부)으로 명시한 문서(설정 파일). 최소 권한 원칙을 실제 설정으로 옮긴 것이다.

## 쉽게 말하면
신입 직원 출입증에 "열 수 있는 문, 결재받고 열 문, 절대 못 여는 문"을 미리 적어 두는 것이다. 매번 물어보면 지치고, 전부 열어 주면 위험하다.

## 자세히
(Claude Code 문서 *Configure permissions*, code.claude.com, 2026-12 기준 — 직접 읽음)
- **세 가지 규칙**: `allow`(자동 허용), `ask`(확인 요청), `deny`(차단). **평가 순서는 deny → ask → allow, 먼저 맞는 규칙이 결과를 정한다.** 구체적인 규칙이라고 우선하지 않는다. 그래서 넓은 deny `Bash(aws *)`는 그보다 좁은 allow `Bash(aws s3 ls)`가 있어도 막는다 — **allow로 deny의 예외를 만들 수 없다.**
- **규칙 문법**: `Tool(specifier)`. 예: `Bash(npm run build)`(정확히 그 명령), `Bash(npm run *)`(접두 일치), `Read(./.env)`, `WebFetch(domain:example.com)`. 도구 이름만 있는 deny(예: `Bash`)는 그 도구를 Claude의 컨텍스트에서 아예 제거한다.
- **민감 파일 차단**: `Read(./.env)`, `Read(./secrets/**)` 같은 Read deny 규칙. 내장 파일 도구(Grep·Glob 포함)에 최선 노력으로 적용되고, Bash 안에서 Claude Code가 분석할 수 있는 `cat`·`head`·리디렉션 등에도 적용된다(문서). 단 모든 우회를 막는다고 보장하지는 않으므로 샌드박스·훅과 함께 쓴다 → [샌드박싱](#sandboxing), [Bash 우회 문제](#bash-loophole).
- **네트워크**: `curl`·`wget` 같은 Bash 네트워크 도구를 deny로 막고 `WebFetch(domain:github.com)`로 허용 도메인만 연다(문서의 권고). 단 deny 규칙이 경로나 `sh -c` 안의 같은 프로그램까지 항상 막지는 않는다.
- **래퍼·연산자 처리**: `timeout`, `time`, `nice`, `nohup`, `stdbuf` 같은 래퍼는 매칭 전에 벗겨 `Bash(npm test *)`가 `timeout 30 npm test`에도 맞는다. 환경 변수 접두(`NODE_ENV=test npm test`)도 allow는 알려진 안전 변수만 넘어가지만 deny는 어떤 접두도 넘어가 매칭한다. `&&` 뒤가 비어 파싱 불가한 명령은 allow 규칙으로 승인되지 않는다.
- **정책 문서에 담을 항목(해석)**: 허용 도구, 쓰기 가능 경로, 외부 도메인, 비밀 경로 거부, 위험 명령(`rm`, `git push --force`) 확인, 설정 파일의 범위(조직 관리형·사용자·프로젝트)와 책임자, 변경 시 승인 절차 → [에이전트 지침 승인](#approve-agent-instructions).
- **운영 팁**: 규칙을 작게 유지하고(규칙 수십 개는 대개 취향), 예외 없는 것은 deny·훅으로, 가이드는 CLAUDE.md로 → [CLAUDE.md vs 훅](#claude-md-vs-hook).

## 그림으로 보기
```mermaid
flowchart TD
    A["에이전트의 행동 요청"] --> D{"deny 규칙에 맞음?"}
    D -->|"예"| X["차단"]
    D -->|"아니오"| K{"ask 규칙에 맞음?"}
    K -->|"예"| Q["사용자 확인"]
    K -->|"아니오"| L{"allow 규칙에 맞음?"}
    L -->|"예"| O["자동 실행"]
    L -->|"아니오"| M["모드에 따라 확인 또는 실행"]
```
```mermaid
flowchart LR
    P["정책 문서"] --> R1["allow: npm run *"]
    P --> R2["ask: git push"]
    P --> R3["deny: Read(./.env)"]
```

## 예시
```json
{
  "permissions": {
    "allow": ["Bash(npm run *)"],
    "deny": ["Read(./.env)", "Read(./secrets/**)", "Bash(curl *)"]
  }
}
```
- 교육 포인트: "AI에게 출입증을 줄 때 문별로 권한 표를 만든다"는 개념.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 권한 정책 | 도구·경로별 허용/확인/거부 |
| [최소 권한](#least-privilege) | 정책이 따르는 원칙 |
| [샌드박싱](#sandboxing) | OS 수준 격리(정책과 병행) |
| [허용 목록 vs 거부 목록](#allowlist-vs-denylist) | 설계 선택 |

## 더 읽을거리
- [Configure permissions (Claude Code)](https://code.claude.com/docs/en/permissions) — 규칙 문법·순서·민감 파일 차단(직접 읽음).
