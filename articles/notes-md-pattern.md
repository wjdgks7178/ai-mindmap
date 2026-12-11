# NOTES.md 패턴

> 에이전트가 작업하면서 **컨텍스트 창 밖의 파일(예: NOTES.md)에 진행 상황·발견·결정을 정기적으로 적고, 필요할 때 다시 읽어** 장시간 작업을 이어 가는 실무 관행.

## 쉽게 말하면
시험 중에 머릿속에 다 담을 수 없어 연습장에 중간 계산을 적어 두는 것과 같다. 정신(컨텍스트)이 한 번 비워져도 연습장(파일)만 있으면 방금 하던 계산을 이어 갈 수 있다.

## 자세히
(Anthropic, "Effective context engineering for AI agents" 기준)
- **정의**: 에이전트가 컨텍스트 창 밖에 노트를 정기적으로 저장하고 나중에 다시 불러오는 방식(구조적 노트 작성, structured note-taking, 에이전트 메모리의 한 형태). 예시로 **Claude Code의 할 일 목록**과, 수십 번의 도구 호출에 걸친 진행을 추적하는 **맞춤 에이전트의 NOTES.md**를 든다.
- **언제 쓰나(글의 권고)**: 뚜렷한 이정표가 있는 반복 작업에는 노트 작성, 길게 오가는 대화에는 압축(compaction), 병렬 조사에는 멀티 에이전트.
- **실무 구성**: 프로젝트 루트의 `NOTES.md`(또는 `claude-progress.txt`)에 ① 목표 ② 완료 목록 ③ 진행 중·막힘 ④ 주요 결정과 이유 ⑤ 다음 단계를 둔다. 시작할 때 읽고 의미 있는 진전마다·끝나기 전에 갱신하도록 지시한다.
- **메모리 도구와의 관계**: Claude API 메모리 도구는 파일 기반으로 정보를 컨텍스트 밖에 저장·조회한다. API가 시스템 프롬프트에 "컨텍스트가 언제든 리셋될 수 있으니 기록되지 않은 진행은 잃는다고 가정하라(ASSUME INTERRUPTION)"는 프로토콜을 자동 추가한다고 문서에 나온다.
- **한계**: 노트가 길어지면 읽는 비용이 늘고 낡은 내용이 오해를 부른다([노트 위생](#note-hygiene)). 민감 정보는 넣지 않는다.
- **관련**: [진행 파일](#progress-file)은 이 패턴의 구체적 형태, [에이전트 메모리](#agentic-memory)는 더 넓은 개념, [포켓몬 사례](#pokemon-agent-notes)가 대표 시연.

## 그림으로 보기
```mermaid
flowchart LR
    W["작업 중 에이전트"] -->|의미 있는 진전마다 기록| N["NOTES.md"]
    N -->|컨텍스트 리셋 후 다시 읽기| W2["새 컨텍스트의 에이전트"]
    W2 -->|이어서 작업·갱신| N
```

## 예시
```markdown
# NOTES.md
## 목표: 결제 모듈 리팩터링
## 완료: 쿠폰 계산 분리(테스트 통과)
## 진행 중: 환불 로직 — 부분 환불에서 반올림 오차
## 결정: 금액은 정수(원 단위)로 통일 (이유: 부동소수점 오차)
## 다음: 환불 테스트 추가 → 영수증 PDF
```
에이전트에게 "작업 시작 전 NOTES.md를 읽고, 끝나기 전에 갱신하라"고 지시한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NOTES.md | 파일에 쌓는 작업 메모(수동·자유 형식) |
| 압축(compaction) | 대화를 요약해 새 창에서 계속 |
| [에이전트 메모리](#agentic-memory) | 세션을 넘어 지식을 보관하는 더 넓은 설계 |
| [결정 로그](#decision-log) | 결정의 이유를 영구 보관 |

## 더 읽을거리
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — 구조적 노트 작성(열어서 읽음)
- [Claude Docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) — 메모리 프로토콜(열어서 읽음)
