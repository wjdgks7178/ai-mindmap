# 서브에이전트 도구 제한

> 서브에이전트가 쓸 수 있는 도구를 **허용 목록(`tools`)** 또는 **거부 목록(`disallowedTools`)** 으로 좁히는 설정. 최소 권한 원칙을 적용하는 가장 쉬운 방법이다.

## 쉽게 말하면
인턴에게 회사의 모든 열쇠를 주지 않고 자기 일에 필요한 방 열쇠만 준다. 코드 리뷰어는 코드를 읽기만 하면 되므로 파일을 고치는 열쇠는 필요 없다.

## 자세히
(Claude Code 문서 *Sub-agents*, 직접 확인)
- **기본값**: `tools`를 생략하면 서브에이전트가 쓸 수 있는 **모든 도구(MCP 도구 포함)를 상속**한다.
- **허용 목록**: `tools: Read, Grep, Glob, Bash`처럼 쓰면 그 도구만 쓴다(쉼표 문자열 또는 YAML 목록).
- **거부 목록**: `disallowedTools: Write, Edit`는 나머지를 유지한 채 해당 도구만 뺀다.
- **둘 다 쓸 때**: 먼저 `disallowedTools`를 적용하고, 남은 풀에서 `tools`를 해석한다. 양쪽에 있는 도구는 제거된다.
- **MCP 단축**: `mcp__github__*`는 한 서버의 도구 전체를 부여, `disallowedTools`의 `mcp__*`는 모든 MCP 도구를 제거.
- **백그라운드 서브에이전트**는 포그라운드보다 작은 기본 도구 집합을 가진다.
- **함정**: `Bash`가 있으면 셸 명령으로 파일을 바꿀 수 있다. 특정 명령을 막으려면 `permissions.deny`에 `Bash(...)` 규칙을 둔다 → 도구 이름만 막았다고 안전한 것이 아니다.
- **설계 요령(해석)**: 조사·리뷰형은 읽기 전용(Read·Grep·Glob), 실행형은 필요한 명령만, 외부 연동 도구는 꼭 필요할 때만. 허용 목록이 거부 목록보다 안전한 기본값이다(새 도구가 생겨도 자동으로 열리지 않음).

## 그림으로 보기
```mermaid
flowchart TD
    A["tools 생략"] --> B["전체 상속"]
    C["tools: Read, Grep"] --> D["그 도구만"]
    E["disallowedTools: Write"] --> F["전체 − Write"]
```
```mermaid
flowchart LR
    P["전체 도구 풀"] --> X["disallowedTools 먼저 제거"]
    X --> Y["남은 풀에서 tools로 선택"]
    Y --> Z["최종 도구 집합"]
```

## 예시
```yaml
---
name: reviewer
description: 코드 변경을 읽고 위험을 보고. 수정은 하지 않음
tools: Read, Grep, Glob
---
```
- 교육 포인트: "AI에게 권한을 줄 때 기본은 닫고, 필요한 것만 연다."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `tools` | 허용 목록(그 외는 못 씀) |
| `disallowedTools` | 거부 목록(나머지는 상속) |
| [최소 권한](#least-privilege) | 이 설정이 구현하는 원칙 |
| [서브에이전트 정의 파일](#subagent-definition-file) | 이 필드가 들어 있는 파일 |

## 더 읽을거리
- [Create custom subagents (Claude Code 문서)](https://code.claude.com/docs/en/sub-agents) — Tool access 절(직접 읽음).
