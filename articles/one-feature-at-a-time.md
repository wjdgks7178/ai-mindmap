# 한 번에 기능 하나

> 장시간 코딩 에이전트에게 **한 세션에 기능 하나만** 구현·검증·커밋하게 하는 규칙. 앱 전체를 한 번에 만들려는 과욕 때문에 컨텍스트가 끊기는 실패를 막는다.

## 쉽게 말하면
요리사가 코스 요리 전체를 동시에 만들다 주방이 엉망이 되면 다음 교대자는 어느 접시가 어디까지 됐는지 알 수 없다. 한 접시씩 완성해 내놓으면 중간에 교대해도 문제가 없다.

## 자세히
(Anthropic Engineering, "Effective harnesses for long-running agents" 기준)
- **관찰된 실패**: 에이전트가 "한꺼번에 너무 많은 것을 하려는" 경향이 있어, 높은 수준의 프롬프트만으로 앱 전체를 **one-shot**하려 했다.
- **결과**: 구현 도중에 **컨텍스트가 바닥나** 기능이 반쯤 구현되고 기록도 안 남은 채로 다음 세션이 시작됐다. 다음 세션은 무슨 일이 있었는지 짐작해야 했고 앞 작업을 되돌리거나 고치는 데 시간을 썼다.
- **해법**: 코딩 에이전트에게 "**한 번에 기능 하나만**" 작업하라고 지시. 저자들은 이것이 과욕을 막는 데 **결정적**이었다고 한다.
- **함께 쓰는 장치**: [기능 목록 JSON](#feature-list-json)(어떤 기능을 고를지·완료 여부), 기능마다 end-to-end 테스트 후에만 `passes: true`, 기능이 끝나면 설명적인 git 커밋과 [진행 파일](#progress-file) 갱신.
- **다세션 메모리 패턴(Claude 메모리 도구 문서)**도 같은 원칙: 한 번에 한 기능, 코드를 쓴 시점이 아니라 end-to-end 검증이 끝난 뒤에야 완료로 표시해 진행 로그를 정확하게 유지.
- **크기 가늠**: 기능 하나가 한 컨텍스트 창 안에서 구현·테스트·커밋까지 끝나는 크기여야 한다. 너무 크면 하위 기능으로 쪼갠다(일반 권고).

## 그림으로 보기
```mermaid
flowchart LR
    L["기능 목록 200개"] --> P["하나 선택"]
    P --> I["구현"]
    I --> T["end-to-end 테스트"]
    T -->|통과| C["커밋 + 진행 파일 갱신 + passes=true"]
    C --> P2["다음 기능 또는 세션 종료"]
```
```mermaid
flowchart TB
    X["한 번에 전부 구현 시도"] --> Y["컨텍스트 소진"] --> Z["반쪽 구현 + 기록 없음"] --> W["다음 세션이 추측"]
```

## 예시
에이전트 지시문: "features.json에서 passes=false인 항목 하나를 골라 구현하고, 브라우저 테스트로 확인한 뒤, git 커밋하고 claude-progress.txt에 한 줄 적어라. 그 다음 항목으로 넘어가지 말고 세션을 종료해도 좋다."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 한 번에 기능 하나 | 세션당 작업 범위를 제한 |
| one-shot 시도 | 한 번에 전부 만들기(실패 원인) |
| [깨끗한 상태로 끝내기](#clean-state-end) | 세션 종료 시 코드 상태 규칙 |
| [초기화 에이전트](#initializer-agent) | 기능 목록을 만든 첫 세션 |

## 더 읽을거리
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — 과욕 실패와 해법(열어서 읽음)
- [Claude Docs: Memory tool — Multisession pattern](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) — 한 번에 한 기능 원칙
