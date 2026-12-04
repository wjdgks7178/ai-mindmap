# Compact instructions 절

> CLAUDE.md에 "# Compact instructions" 절을 두어, Claude Code가 대화를 압축(compact)할 때 무엇을 우선 보존할지 기준을 적어 두는 방법.

## 쉽게 말하면
회의록을 줄여 쓸 때 "결정 사항과 숫자는 꼭 남겨"라고 미리 말해 두는 것이다. 지시가 없으면 요약자가 중요하다고 판단하는 것만 남는다. 압축 지침은 그 판단 기준을 프로젝트에 맞게 정해 준다.

## 자세히
(출처: Claude Code 비용 관리 문서, Agent SDK 에이전트 루프 문서를 열어 확인, 2026-12-04.)
- **한 번만 쓰는 방법**: `/compact Focus on code samples and API usage`처럼 명령에 초점을 줄 수 있다(비용 문서).
- **항상 적용하는 방법**: 프로젝트 루트 CLAUDE.md에 다음처럼 적는다(문서 예시).
```markdown
# Compact instructions

When you are using compact, please focus on test output and code changes
```
- **SDK 문서의 설명**: 압축기는 CLAUDE.md를 다른 맥락처럼 읽으므로 요약 지시 절을 넣을 수 있고, 절 제목은 자유 형식이며 의도로 매칭한다. 문서의 예시 지침: 현재 과제 목표와 완료 기준, 읽거나 수정한 파일 경로, 테스트 결과·오류 메시지, 결정과 그 이유를 보존.
- **왜 CLAUDE.md인가**: 압축은 오래된 메시지를 요약으로 대체하므로 대화 초반의 구체적 지시가 사라질 수 있다. 지속해야 할 규칙은 매 요청에 다시 주입되는 CLAUDE.md에 둔다(SDK 문서).
- **관련 장치**: `PreCompact` 훅으로 압축 전에 전체 대화록을 보관, `/compact`로 수동 압축.
- **함정**: 압축은 요약이라 정확한 값은 손실될 수 있다([요약의 손실 위험](#lossy-summary-risk)). 정확한 값은 파일에 남긴다.

## 그림으로 보기
```mermaid
flowchart TD
  C["컨텍스트가 한도에 접근"] --> K["압축 실행"]
  M["CLAUDE.md: Compact instructions"] --> K
  K --> S["요약 + 최근 교환 유지"]
  S --> N["지시한 항목은 보존"]
```
```mermaid
flowchart LR
  A["수동: /compact Focus on ..."] --> X["그 압축 한 번"]
  B["CLAUDE.md 절"] --> Y["모든 압축에 적용"]
```

## 예시
```markdown
# Compact instructions
압축할 때 항상 보존: 현재 목표와 완료 조건, 수정한 파일 경로,
실패한 테스트 이름과 오류 메시지, 이미 내린 설계 결정과 이유.
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Compact instructions | 압축 시 보존 기준 |
| `/compact 초점` | 한 번 쓰는 초점 지시 |
| [요약의 손실 위험](#lossy-summary-risk) | 보존 지시를 해도 남는 한계 |
| [압축 후 캐시 재구성](#expected-cache-rebuild) | 압축 뒤 비용 변화 |

## 더 읽을거리
- [Manage costs effectively (Claude Code)](https://code.claude.com/docs/en/costs) — 압축 지침 예시(열어서 확인).
- [How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop) — Automatic compaction, 요약 지침(열어서 확인).
