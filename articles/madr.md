# MADR 템플릿

> Markdown Architectural Decision Records. 아키텍처 결정을 **고려한 선택지와 장단점, 결정자·상태까지** 일정한 Markdown 구조로 남기는 가볍고 널리 쓰이는 ADR 양식. 최신 안정판은 4.0.0(2024-09-17).

## 쉽게 말하면
회의록을 "무슨 문제였나 → 어떤 안들이 있었나 → 무엇으로 정했고 왜인가" 순서로 정해진 양식에 적는 것이다. 몇 달 뒤 "왜 이렇게 했지?" 하고 물을 때 양식 하나만 열면 답이 있다.

## 자세히
(adr.github.io/madr 기준, 2026-12 확인)
- **섹션(전체 템플릿)**:
  - 머리말(선택): status, date, decision-makers, consulted, informed
  - **제목**: 해결한 문제와 찾은 해법을 담은 짧은 제목
  - **Context and Problem Statement**: 배경과 문제(자유 서술 또는 이야기 형태)
  - Decision Drivers(선택): 결정에 영향을 준 힘·관심사
  - **Considered Options**: 비교한 대안들
  - **Decision Outcome**: 선택한 옵션과 정당화. Consequences(선택)로 좋은·나쁜 영향을 나열
  - Confirmation(선택): 결정 준수를 확인하는 방법(리뷰, ArchUnit 테스트 등)
  - Pros and Cons of the Options(선택): 옵션별 Good/Bad/Neutral 논거
  - More Information(선택): 추가 증거, 팀 합의, 재검토 기준, 링크
- **가볍게 쓰기**: Context, Considered Options, Decision Outcome 외에는 선택이라 지우면 가벼운 기록이 된다. 4.0.0에는 "bare"·"minimal" 템플릿도 있다(문서는 세부 설명 안 함).
- **파일 이름**: `NNNN-제목을-대시로-연결.md`, 연속 번호, 소문자, `decisions/` 폴더에 둔다(10,000건 미만 가정).
- **상태 값(제안)**: proposed, rejected, accepted, deprecated, `superseded by ADR-NNNN`. 확장 가능([ADR 대체·폐기](#adr-superseded)).
- **버전 이력**: 3.0.0-beta에서 "Any Decision Records"로 잠시 불렸다가 4.0.0-beta에서 "Architectural"로 돌아왔고 약어는 그대로. MADR 3.0.0은 도구 지원이 없었다고 문서가 언급.
- **다른 양식과 비교**: Nygard ADR(제목·상태·맥락·결정·결과), 한 문장 [Y-Statement](#y-statement), ISO/IEC/IEEE 42010 부록 A의 9개 항목, YAML 기반 DRF·YADR(adr.github.io/adr-templates).

## 그림으로 보기
```mermaid
flowchart TB
    A["Context & Problem"] --> B["Decision Drivers (선택)"]
    B --> C["Considered Options"]
    C --> D["Decision Outcome<br/>선택 + 이유"]
    D --> E["Consequences"]
    C --> F["Pros and Cons of Options (선택)"]
    D --> G["Confirmation (선택)"]
```

## 예시
```markdown
---
status: accepted
date: 2026-12-11
decision-makers: 플랫폼팀
---
# 이벤트 저장소로 PostgreSQL을 사용한다

## Context and Problem Statement
주문 이벤트를 …
## Considered Options
* PostgreSQL
* Kafka 단독
## Decision Outcome
Chosen option: "PostgreSQL", because 운영 경험이 있고 …
```
저장 위치 `docs/decisions/0007-use-postgresql-for-events.md`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MADR | 선택지·장단점까지 담는 표준 Markdown 양식 |
| Nygard ADR | 더 단순한 5항목 양식 |
| [Y-Statement](#y-statement) | 한 문장 경량 양식 |
| [ADR](#adr) | 결정 기록이라는 개념 자체 |

## 더 읽을거리
- [MADR 공식 페이지](https://adr.github.io/madr/) — 템플릿·버전·파일 명명(열어서 읽음)
- [ADR Templates](https://adr.github.io/adr-templates/) — Nygard·Y-Statement·42010·DRF 비교(열어서 읽음)
