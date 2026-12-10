# 결정 기록(ADR)

> ADR(Architecture Decision Record, 아키텍처 결정 기록)은 **하나의 중요한 설계 결정을 맥락·결정·결과와 함께 짧은 문서 한 장으로 남기는 방식**이다. 코드는 "무엇"을 보여 주지만 "왜"는 보여 주지 않기 때문에 쓴다.

## 쉽게 말하면
집을 고칠 때 "왜 이 벽을 헐지 않았는가"를 적어 둔 메모다. 몇 년 뒤 새 주인이 그 벽을 헐려고 할 때, 메모에 "배관이 지나가서"라고 적혀 있으면 실수를 피한다. 에이전트도 매 세션 기억을 잃으므로 같은 메모가 필요하다.

## 자세히
(Michael Nygard "Documenting Architecture Decisions"(2011-11-15), adr.github.io 직접 확인, 2026-12-10.)
- **문제**: 프로젝트에서 가장 추적하기 어려운 것은 결정의 동기다. 이유를 모르는 사람은 ① 맹목적으로 받아들이거나 ② 맹목적으로 바꾼다. 둘 다 위험하며, 맹목적 수용이 쌓이면 팀이 아무것도 바꾸기 두려워한다.
- **Nygard 형식(원조)**: 제목(짧은 명사구) / **Context**(힘들의 긴장, 가치 중립적 사실) / **Decision**(능동태 "We will …") / **Status**(proposed·accepted·deprecated·superseded) / **Consequences**(긍정·부정·중립 모두). 분량은 1~2쪽, 마치 미래 개발자와 대화하듯 쓴다.
- **운영 규칙**: 저장소의 `doc/arch/adr-NNN.md`에 Markdown으로, 번호는 순차 증가하며 재사용하지 않는다. 결정이 뒤집히면 옛 문서를 지우지 않고 **superseded**로 표시하고 새 ADR을 링크한다. 한 ADR의 결과는 다음 ADR의 맥락이 된다.
- **다른 템플릿**(adr.github.io): **MADR**(고려한 선택지와 장단점·결정자·확인 방법까지 포함), **Y-Statement**("~의 맥락에서, ~문제에 직면해, ~을 택하기로 했다. ~을 얻기 위해 ~을 감수하며"), ISO/IEC/IEEE 42010 부속서 템플릿. 모음 전체를 결정 로그(decision log)라 부른다.
- **에이전트 시대의 용도**: [문서를 기록 시스템으로](#docs-as-system-of-record) 둘 때 ADR이 "왜 이렇게 만들었나"를 담당한다. 에이전트가 반복해서 같은 설계를 되돌리는 것을 막는다.
- 주의: 모든 결정을 쓰지 않는다. 구조·비기능 특성·의존성·인터페이스·구축 기법에 영향을 주는 결정만(원문 기준).

## 그림으로 보기
```mermaid
flowchart LR
  C["맥락: 힘들의 긴장"] --> D["결정: We will ..."]
  D --> R["결과: 장점·단점 모두"]
  R --> N["다음 ADR의 맥락"]
  S["상태: proposed → accepted"] -.-> D
```
```mermaid
flowchart TD
  A1["ADR-007 수락"] --> B["상황 변화"]
  B --> A2["ADR-015 작성"]
  A2 --> A1x["ADR-007: superseded by 015<br/>삭제하지 않음"]
```

## 예시
```
# ADR 9: 상태 저장에 SQLite 체크포인터 사용
상태: accepted
맥락: 단일 서버, 동시 쓰기 적음, 운영 부담 최소화 필요
결정: 개발·소규모 운영은 SQLite, 확장 시 Postgres로 교체한다
결과: 설정이 쉽다. 다중 서버에서는 못 쓴다 → 확장 시 ADR 재검토
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ADR | 결정 하나와 그 이유, 불변에 가까운 기록 |
| README·설계서 | 현재 상태 설명, 이유는 빠지기 쉬움 |
| [구조화 노트](#structured-notes) | 에이전트가 작업 중 남기는 메모 |
| 회의록 | 논의 전체, 결정은 묻힘 |

## 더 읽을거리
- [Documenting Architecture Decisions (Nygard, 2011)](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — ADR 원문, 직접 읽음.
- [Architectural Decision Records (adr.github.io)](https://adr.github.io/) — 정의·용어, 직접 읽음.
- [ADR Templates](https://adr.github.io/adr-templates/) — MADR·Nygard·Y-Statement 비교, 직접 읽음.
