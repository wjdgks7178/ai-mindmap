# stderr를 이유로 전달

> 훅이 **종료 코드 2로 끝나면 stderr에 쓴 내용이 "차단 이유"로 Claude에게 전달**된다. 그래서 차단 훅의 오류 메시지는 Claude가 읽고 고칠 수 있게 짧고 구체적으로 써야 한다.

## 쉽게 말하면
검사대에서 "불합격"이라는 도장만 찍으면 학생은 뭘 고칠지 모른다. 쪽지에 "3번 문항 단위가 빠졌음"이라고 적어 줘야 고친다. stderr가 그 쪽지다.

## 자세히
(출처: Claude Code 공식 Hooks 문서의 Exit codes 절, 2026-12-04 열어 확인.)
- **종료 코드 2**: 차단 오류. 출력이 일반 텍스트이거나 없을 때 "Your stderr is the reason", 즉 stderr가 이유가 된다. JSON이 파싱 불가이거나 스키마 검증에 실패해도 차단은 유지되고 stderr가 이유로 쓰인다.
- **종료 코드 0**: 성공. 문서는 "Claude never sees stderr from a hook that exits 0"이라고 적는다. 경고를 Claude에게 보이려면 0이 아니라 2를 써야 한다.
- **종료 코드 1 등 다른 값**: 비차단 오류. 정책 강제는 `exit 2`로 한다.
- **이벤트별 목적지**: `Stop`은 Claude를 계속 일하게 하고, `PostToolUse`는 도구가 이미 실행됐으므로 막지는 못하지만 stderr를 Claude에게 보여 준다. `SessionStart`·`SessionEnd` 등은 stderr가 **사용자에게만** 보인다.
- **`continue:false` 우선**: JSON이 있으면 Stop·SubagentStop에서 이것이 종료 코드 2보다 우선한다.
- **`PreToolUse` 예(문서)**: 차단 시 Claude는 `PreToolUse:Bash hook error: [...]: Blocked: rm commands are not allowed` 형태로 도구 오류를 받는다.
- **쓰기 요령(해석)**: 어떤 파일·줄·규칙이 문제인지, 고치는 방법 한 줄, 로그는 짧게 잘라 낸다. 셸에서 stdout 출력은 `1>&2`로 stderr로 보낸다.

## 그림으로 보기
```mermaid
flowchart LR
  S["훅 스크립트"] --> X{"종료 코드"}
  X -->|"0"| OK["성공 · stderr는 Claude가 못 봄"]
  X -->|"2"| B["차단 · stderr가 이유로 Claude에게"]
  X -->|"그 외"| N["비차단 오류 · 계속 진행"]
```
```mermaid
sequenceDiagram
  participant C as Claude
  participant H as 훅
  C->>H: 이벤트 발생
  H-->>C: exit 2 + stderr "src/a.ts 12행 타입 오류"
  C->>C: 이유를 읽고 수정
```

## 예시
```bash
#!/bin/bash
# Stop 훅: 타입체크 실패 시 오류를 stderr로 보내고 차단
out=$(pnpm tsc --noEmit 2>&1) || { echo "타입 오류:" >&2; echo "$out" | head -20 >&2; exit 2; }
```
- 흔한 실수: 오류를 stdout에만 쓰고 `exit 1`로 끝내면 차단되지 않고 Claude도 이유를 못 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| exit 2 + stderr | 차단하고 이유를 Claude에게 전달 |
| exit 0 + stderr | Claude는 stderr를 못 봄 |
| exit 1 | 비차단 오류, 강제 안 됨 |
| [Stop 훅 완료 게이트](#stop-hook-gate) | stderr 전달을 쓰는 대표 사례 |
| [훅 종료 코드 규약](#hook-exit-codes) | 코드별 의미 전체 |

## 더 읽을거리
- [Hooks reference](https://code.claude.com/docs/en/hooks) — 종료 코드 표와 이벤트별 stderr 목적지(열어 확인).
- [Best practices](https://code.claude.com/docs/en/best-practices) — Stop 훅 예시(열어 확인).
