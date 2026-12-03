# AGENTS.md는 목차

> 에이전트용 지침 파일(AGENTS.md)을 **모든 규칙을 담은 백과사전이 아니라, 자세한 문서로 안내하는 약 100줄짜리 목차**로 쓰는 설계 원칙이다. 상세 내용은 `docs/` 같은 기록 체계에 두고 에이전트가 필요할 때 찾아 읽게 한다(점진적 공개).

## 쉽게 말하면
회사 신입에게 **500쪽 사규 책**을 던져 주면 아무도 읽지 못한다. 대신 **한 장짜리 안내도**("재무는 3층 매뉴얼, 보안은 이 문서")를 주고 필요할 때 해당 매뉴얼을 찾게 하는 편이 일이 된다.

## 자세히
(출처: OpenAI "Harness engineering"(본문을 열어 확인, 글 날짜는 사용자 지식 기반 기록상 2026-02-11), 사용자 지식 기반 `wiki/concepts/harness-engineering.md`. 2026-12-03 확인. 수치는 OpenAI 팀 자체 보고.)
- **실패한 초기 방식**: 하나의 큰 지침 파일은 **컨텍스트를 잠식**하고(모두 중요하면 아무것도 중요하지 않음), **금방 낡으며**, **기계적으로 검증하기 어려웠다.** 그래서 AGENTS.md를 **약 100줄**로 유지하고 목차로 썼다.
- **기록 시스템(system of record)으로서의 `docs/`**: 설계 문서, 실행 계획(active/completed), 제품 스펙, 품질 등급, 기술 부채 추적 등을 구조화해 둔다. **린터와 CI가 최신성·교차 링크·구조를 검사**하고, 주기적인 **"doc-gardening" 에이전트**가 코드와 어긋난 문서를 찾아 수정 PR을 연다.
- **점진적 공개(progressive disclosure)**: 항상 로드되는 건 짧은 목차뿐이고, 상세 문서는 에이전트가 필요할 때 연다. Claude Code에서도 같은 맥락 — CLAUDE.md는 200줄 미만 권장, 작업별 절차는 스킬로 → [스킬과 CLAUDE.md 분담](#skills-vs-claude-md).
- **목차에 넣을 것(일반론)**: 프로젝트 한 줄 설명, 빌드·테스트 명령, 핵심 규칙 몇 개, 어떤 문서가 어디 있는지의 링크 목록, 하지 말아야 할 것.
- **주의**: 목차가 참조하는 문서가 낡으면 오히려 틀린 길을 안내한다 → 최신성 검사가 필요. 글의 저자들도 장기 일관성은 미해결 문제라고 인정한다.
- **한계**: 이 결과는 해당 저장소의 구조·도구에 강하게 의존하며 그대로 일반화하기 어렵다는 단서가 원문에 있다.

## 그림으로 보기
```mermaid
flowchart TD
  A["AGENTS.md<br/>약 100줄 목차"] --> D1["docs/ARCHITECTURE.md"]
  A --> D2["docs/design-docs/"]
  A --> D3["docs/exec-plans/"]
  A --> D4["docs/product-specs/"]
  A --> D5["QUALITY_SCORE.md"]
```
```mermaid
flowchart LR
  B["거대한 AGENTS.md"] --> X["컨텍스트 잠식·낡음·검증 불가"]
  M["목차 + docs/"] --> OK["필요할 때만 읽음"]
```

## 예시
```markdown
# AGENTS.md (요약본)
- 빌드: `pnpm build`  /  테스트: `pnpm test`
- 구조 개요: docs/ARCHITECTURE.md
- 결제 규칙: docs/design-docs/payments.md
- 진행 중 계획: docs/exec-plans/active/
- 금지: main 직접 푸시, .env 커밋
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| AGENTS.md(목차형) | 짧은 안내도, 상세는 링크 |
| 백과사전형 지침 | 모든 규칙을 한 파일에 — 낡고 무거움 |
| README | 사람용 소개(에이전트용 지침과 겹칠 수 있음) |
| [CLAUDE.md](#claude-md) | Claude Code의 지침 파일 |
| [에이전트 가독성](#legibility) | 에이전트가 볼 수 있는 곳에 정보가 있어야 한다는 원칙 |

## 더 읽을거리
- [Harness engineering: leveraging Codex in an agent-first world (OpenAI)](https://openai.com/index/harness-engineering/) — AGENTS.md 목차화와 docs/ 기록 체계(열어서 확인).
