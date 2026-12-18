# CLAUDE.md vs 훅

> **CLAUDE.md는 Claude에게 주는 "맥락(지침)"이고, 훅·설정은 "강제 장치"다.** 지침은 잘 쓰면 대체로 따르지만 어길 수 있고, 훅과 관리형 설정은 Claude의 판단과 무관하게 **항상** 실행·적용된다. 꼭 지켜야 하면 강제 쪽에, 습관·스타일은 지침 쪽에 둔다.

## 쉽게 말하면
사무실 벽의 "퇴근 전 가스 밸브를 잠그세요" 안내문(CLAUDE.md)과 가스 밸브가 잠기지 않으면 문이 안 열리는 잠금장치(훅)의 차이다. 안내문은 대부분 지켜지지만 바쁜 날엔 놓칠 수 있다. 잠금장치는 예외가 없다.

## 자세히
(Claude Code 문서 "How Claude remembers your project"와 "Automate actions with hooks"를 2026-12-18에 직접 읽음)
- **CLAUDE.md의 성격**: 문서의 표현으로 "Claude treats CLAUDE.md files and auto memory as context. They aren't enforced configuration." 어떤 행동을 Claude의 판단과 상관없이 막으려면 **PreToolUse 훅**을 쓰라고 안내한다. 지침은 **구체적이고 간결할수록** 더 일관되게 지켜진다.
- **쓰는 요령(문서)**: 검증 가능한 만큼 구체적으로, 파일당 **200줄 이내**를 목표로(길면 컨텍스트를 더 먹고 준수율이 떨어짐), 일부 코드에만 해당하는 지침은 `.claude/rules/`의 경로 한정 규칙으로 옮긴다. `@path` 임포트는 정리에는 도움이 되지만 컨텍스트 비용은 줄이지 않는다. 지침끼리 충돌하면 Claude가 임의로 하나를 고를 수 있다.
- **훅의 성격**: 사용자가 정의한 쉘 명령이 수명주기 특정 시점에 **항상** 실행되는 "결정적 제어". 판단이 필요한 경우엔 prompt·agent 훅으로 모델이 판정할 수도 있다.
- **조직 수준(문서)**: 관리형 CLAUDE.md는 **행동 지침**, 관리형 설정은 **기술적 강제**(예: 샌드박스 강제 `sandbox.enabled`). "설정 규칙은 Claude가 무엇을 하기로 하든 클라이언트가 강제한다. CLAUDE.md는 행동을 형성하지만 하드 강제 계층이 아니다."
- **선택 기준(해석)**
  | 필요 | 쓸 것 |
  |---|---|
  | 코딩 스타일, 용어, 빌드 명령 안내 | CLAUDE.md |
  | 위험 명령 차단, 테스트 통과 강제, 포맷 자동 적용 | 훅 |
  | 샌드박스·권한 정책 | 설정(관리형이면 조직 강제) |

## 그림으로 보기
```mermaid
flowchart LR
    G["규칙을 지키게 하고 싶다"] --> Q{"예외가 허용되나?"}
    Q -->|"예: 스타일·습관"| M["CLAUDE.md 지침"]
    Q -->|"아니오: 안전·검증"| H["훅 / 설정으로 강제"]
```
```mermaid
flowchart TD
    A["CLAUDE.md"] --> C["Claude의 컨텍스트에 들어감"]
    C --> D["Claude가 판단해 따름: 대체로"]
    B["훅·설정"] --> E["클라이언트가 직접 실행·차단"]
    E --> F["Claude의 판단과 무관: 항상"]
```

## 예시
- CLAUDE.md: "테스트는 `npm test`로 실행한다." → 안내.
- 훅: 파일 편집 후 자동 포맷터 실행, `rm -rf` 같은 명령 차단, 끝내기 전 테스트 강제([Stop 훅](#stop-hook-enforcement)).
- 교육 포인트: "AI에게 부탁(프롬프트)"과 "시스템이 강제(가드레일)"의 차이를 직장 규정과 시스템 잠금에 비유해 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CLAUDE.md | 맥락·지침, 어길 수 있음 |
| 훅 | 결정적 실행, 예외 없음 |
| 관리형 설정 | 조직이 강제하는 기술적 제한 |
| [스킬 vs CLAUDE.md](#skills-vs-claude-md) | 필요할 때만 불러오는 절차 vs 항상 로드되는 지침 |

## 더 읽을거리
- [How Claude remembers your project](https://code.claude.com/docs/en/memory) — CLAUDE.md는 맥락이라는 설명, 200줄 권고, 관리형 설정과의 구분을 확인.
- [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide) — 훅의 결정적 제어와 prompt·agent 훅을 확인.
