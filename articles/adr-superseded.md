# ADR 대체·폐기 관리

> 결정이 바뀌어도 **옛 ADR을 지우지 않고** 상태를 `superseded`(대체됨)나 `deprecated`(폐기)로 바꾸고 새 ADR을 가리키게 하는 규칙. "예전에 왜 그렇게 했는가"의 기록을 남긴다.

## 쉽게 말하면
법률이 개정되어도 옛 조문을 도서관에서 없애지 않고 "○년 개정으로 대체됨" 딱지를 붙여 보관한다. 그래야 "왜 바꿨는지, 예전엔 어땠는지"를 나중에도 따져 볼 수 있다.

## 자세히
(Michael Nygard, "Documenting Architecture Decisions", 2011-11-15 기준)
- **핵심 규칙**: 옛 결정은 **삭제하지 않는다.** 더 이상 유효하지 않아도 "그 결정이 무엇이었는가"를 아는 것이 여전히 유용하기 때문에 superseded로 표시해 둔다.
- **상태 값**: Proposed(이해관계자 미합의) / Accepted(합의) / Deprecated 또는 Superseded(이후 ADR이 결정을 바꾸거나 뒤집음 — 기록이 **대체 ADR을 참조**).
- **번호**: 순차적·단조 증가이며 **번호를 재사용하지 않는다.** 글의 파일 패턴은 `doc/arch/adr-NNN.md`.
- **구조**: 제목(명사구), Context(중립적 사실과 긴장 관계), Decision("We will…"로 시작하는 능동 문장), Consequences(긍정·부정·중립 영향 모두). 한두 쪽 이내, 상태 항목 포함.
- **왜 지우지 않나(Nygard)**: 근거가 기록되지 않으면 개발자가 과거 결정을 맹목적으로 따르거나 맹목적으로 뒤집게 된다. 작고 모듈화된 기록이 거대한 명세서보다 최신으로 유지되고 읽힌다.
- **MADR의 표기**: 상태에 `superseded by ADR-NNNN`을 쓰도록 제안한다([MADR](#madr)). 새 ADR의 맥락에는 "ADR-0007을 대체한다"고 적어 양방향 링크를 남긴다.
- **실무 팁**: ① 옛 ADR 맨 위 상태 줄만 고친다(본문은 불변) ② 새 ADR이 이유를 설명 ③ 목차(결정 로그)에서 상태별 필터 ④ 에이전트가 읽을 때 superseded를 무시하도록 규칙을 둔다(일반 권고).

## 그림으로 보기
```mermaid
flowchart LR
    A["ADR-0003<br/>상태: accepted"] -->|새 사정 발생| B["ADR-0012 작성<br/>상태: accepted"]
    A2["ADR-0003<br/>상태: superseded by ADR-0012<br/>본문 유지"] --- B
    B -->|맥락에 명시| A2
```
```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Accepted
    Proposed --> Rejected
    Accepted --> Superseded
    Accepted --> Deprecated
```

## 예시
`0003-use-redis-for-sessions.md` 상태를 `superseded by ADR-0012`로 고치고, `0012-move-sessions-to-postgres.md`의 Context에 "ADR-0003의 Redis 세션 저장이 운영 비용 문제로 …"라고 쓴다. 0003은 그대로 남는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| superseded | 새 결정이 옛 결정을 대체 |
| deprecated | 더 쓰지 않지만 대체안이 없을 수 있음 |
| rejected | 채택되지 않은 제안 |
| 삭제 | ADR에선 하지 않음 |

## 더 읽을거리
- [Nygard: Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — 원 글(열어서 읽음)
- [MADR 공식 페이지](https://adr.github.io/madr/) — 상태 값 제안
