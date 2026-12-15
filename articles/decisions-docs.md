# 결정 문서 docs/decisions

> **결정 문서(Architecture Decision Record, ADR)**는 **"무엇을 왜 그렇게 정했는가"를 짧은 파일 하나로 저장소에 남기는** 기록이다. 회의·채팅에 흩어진 합의를 에이전트와 사람이 모두 읽을 수 있는 곳으로 옮긴다.

## 쉽게 말하면
법원의 판례집과 같다. 판결(결정)만이 아니라 **이유와 상황**이 남아 있어야 나중 사람이 "왜 이렇게 했지?"를 이해하고, 맹목적으로 따르거나 뒤집지 않는다.

## 자세히
(Michael Nygard "Documenting Architecture Decisions", adr.github.io 확인)
- **정의**(adr.github.io): ADR은 단일 아키텍처 결정과 그 근거를 담고, 한 프로젝트의 ADR 모음이 **결정 로그**다.
- **Nygard 형식**
  - **제목**: 번호가 붙은 짧은 명사구(예: "ADR 9: LDAP for Multitenant Integration").
  - **맥락(Context)**: 기술·정치·사회·프로젝트 요인을 **중립적 사실**로, 긴장 관계를 드러내며.
  - **결정(Decision)**: "We will ..."로 시작하는 능동태 문장.
  - **상태(Status)**: proposed → accepted, 나중에 deprecated/superseded(대체 문서 참조).
  - **결과(Consequences)**: 적용 후 상황 — 긍정·부정·중립 효과를 모두.
- **짧게 쓰는 이유**: 큰 문서는 금방 낡고 읽히지 않는다. 작고 모듈화된 기록이 유지되기 쉽고 신규 인원이 과거 결정의 이유를 이해한다.
- **보관**: 프로젝트 저장소 `doc/arch/adr-NNN.md`(글의 예). 이 지도에서는 `docs/decisions/`처럼 팀 규칙대로. **번호는 순차이며 재사용하지 않고**, 뒤집힌 결정은 지우지 않고 superseded로 표시해 이력을 남긴다.
- **에이전트와의 관계**: OpenAI 하네스 글은 저장소를 에이전트에게 보이는 유일한 기록으로 보고, 채팅·구두 합의는 존재하지 않는 것으로 취급한다(위키 요약 기준). → [저장소가 기억](#repo-as-memory)
- **언제 쓰나**: 되돌리기 비싼 선택(DB·프레임워크·인증 방식·데이터 모델), 여러 대안을 비교한 선택, 반복해서 질문받는 규칙. 사소한 결정은 쓰지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  D["논의·결정"] --> A["ADR 작성: 맥락·결정·결과"]
  A --> R["docs/decisions/0007-*.md 커밋"]
  R --> U["사람·에이전트가 작업 전에 읽음"]
```
```mermaid
flowchart TD
  P["proposed"] --> AC["accepted"]
  AC --> S["superseded: 새 ADR 참조"]
  AC --> DP["deprecated"]
```

## 예시
```markdown
# 0007. 장바구니는 서버에 저장한다
상태: accepted (2026-12-15)
## 맥락
기기 간 유지와 새로고침 복원이 필요하다. 클라이언트 저장은 기기별로 달라진다.
## 결정
We will 장바구니를 서버 DB에 저장하고 세션 ID로 연결한다.
## 결과
+ 기기 간 일관성  − API와 DB 부하 증가  ○ 오프라인 지원은 별도 과제
```
- 에이전트 지시: "큰 설계 결정을 하면 docs/decisions에 ADR을 쓰고 번호를 이어서 붙여라."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 결정 문서(ADR) | 무엇을 왜 정했는지(이유 중심) |
| 실행 계획 | 어떻게 실행할지(작업 중심), 안에 Decision Log를 포함 |
| 회의록 | 논의 전체, 결정이 묻힘 |
| [저장소가 기억](#repo-as-memory) | 상위 원칙 |

## 더 읽을거리
- [Documenting Architecture Decisions (Michael Nygard)](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — 형식과 원칙.
- [Architectural Decision Records (adr.github.io)](https://adr.github.io/) — ADR 정의와 도구 모음.
