# 서브에이전트 description 쓰기

> Claude Code 서브에이전트 정의 파일의 `description` 필드는 **"메인 Claude가 이 서브에이전트에게 언제 일을 넘길지"를 정하는 안내문**이다. 짧게, 위임 시점이 보이게 쓰고, 상세한 지시는 본문(시스템 프롬프트)으로 보낸다.

## 쉽게 말하면
회사 사내 전화번호부에 "경리팀: 영수증·정산 문의, 사용 후 즉시 연락"이라고 적힌 한 줄과 같다. 직원(메인 Claude)은 이 한 줄만 보고 "이건 경리팀에 넘기자"고 판단한다. 설명이 모호하면 아무도 전화하지 않고, 설명이 너무 길면 전화번호부가 두꺼워져 찾기 어렵다.

## 자세히
(Claude Code 문서 "Custom subagents"를 2026-12-18에 직접 읽음. 앞 100,000자 기준)
- **파일 형식**: YAML 프런트매터가 있는 마크다운. 필수는 `name`과 `description`뿐이고 본문이 시스템 프롬프트가 된다. `name`이 없거나 `:`가 들어 있거나 YAML이 깨지면 파일이 건너뛰어진다.
- **description의 역할**: "Claude가 언제 이 서브에이전트에게 위임해야 하는가". Claude는 **작업, `description`, 현재 맥락**을 보고 위임을 결정한다.
- **적극 위임 유도**: description에 **"use proactively"** 같은 문구를 넣으면 더 적극적으로 위임한다.
- **길이 제한 신호**: 내장이 아닌 서브에이전트의 description을 모두 합쳐 **15,000 토큰을 넘으면 경고**가 뜬다. 짧게 쓰고 세부는 시스템 프롬프트(본문)로 옮긴다.
- **명시적 호출도 가능**: 자연어("code-reviewer 서브에이전트를 써서…"), `@"code-reviewer (agent)"` 멘션, 세션 전체 `claude --agent code-reviewer` 또는 `.claude/settings.json`의 `"agent"` 설정.
- **좋은 description의 요소(해석)**: ① 무엇을 하는지 ② 언제 쓰는지(트리거 상황) ③ 쓰지 말아야 할 경우 ④ 필요하면 "use proactively". 예: "코드 변경 후 품질·보안을 검토한다. 변경 직후 적극적으로 사용."

## 그림으로 보기
```mermaid
flowchart TD
    T["사용자 요청"] --> M["메인 Claude"]
    M --> D{"description과 맞나?"}
    D -->|"맞음"| S["서브에이전트에 위임<br/>자체 컨텍스트에서 실행"]
    D -->|"안 맞음"| H["직접 처리"]
    S --> R["요약만 메인에 반환"]
```
```mermaid
flowchart LR
    A["description<br/>언제 부를지 한 줄"] --> B["본문<br/>어떻게 일할지 상세 지시"]
```

## 예시
```markdown
---
name: code-reviewer
description: Reviews code for quality and best practices. Use proactively after code changes.
tools: Read, Glob, Grep
---
You are a code reviewer. ...
```
- 나쁜 예: `description: 도우미` (언제 부를지 알 수 없음). 좋은 예: `description: PR 설명이 필요할 때, diff를 읽고 변경 요약을 작성한다`.
- 교육 포인트: "AI에게 일을 위임하는 문장"을 쓰는 연습 — 직무 기술서 한 줄 쓰기와 같다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| description | 위임 **시점**을 알리는 짧은 안내문 |
| 본문(시스템 프롬프트) | 서브에이전트가 일할 때 따르는 상세 지침 |
| [서브에이전트 정의 파일](#subagent-definition-file) | 두 부분을 담는 마크다운 파일 전체 |
| [스킬 vs CLAUDE.md](#skills-vs-claude-md) | 스킬도 description으로 호출 시점을 정함 |

## 더 읽을거리
- [Custom subagents (Claude Code 문서)](https://code.claude.com/docs/en/sub-agents) — 파일 형식, 위임 방식, "use proactively", 15,000 토큰 경고를 확인.
