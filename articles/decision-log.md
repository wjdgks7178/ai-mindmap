# 결정 로그

> 프로젝트에서 작성·유지하는 **ADR들의 모음**과 그 번호 체계. 낱개 기록이 아니라 시간순으로 쌓인 "왜 이렇게 됐는가"의 연대기다.

## 쉽게 말하면
선박의 항해일지처럼 결정이 날 때마다 한 쪽씩 번호를 붙여 쌓는다. 새로 합류한 선원은 일지를 처음부터 읽으면 배가 왜 이 항로를 가는지 알 수 있다.

## 자세히
(adr.github.io, Nygard 글 기준)
- **정의**: adr.github.io는 프로젝트에서 만들고 유지하는 ADR들의 모음이 **결정 로그(decision log)**라고 설명한다. ADR 하나는 "단일 아키텍처 결정과 그 근거"를 담는다.
- **번호 체계**: 순차적이고 단조 증가, 번호 재사용 금지(Nygard). MADR은 `NNNN-제목.md`, `decisions/` 폴더 권장(10,000건 미만 가정). Nygard 글의 예는 `doc/arch/adr-NNN.md`.
- **저장 위치**: 코드와 같은 저장소에 두면 PR로 결정이 리뷰되고 코드와 함께 버전 관리된다. Nygard는 GitHub의 Markdown 렌더링 덕에 비개발자와도 쉽게 공유됐다고 경험을 적었다.
- **로그 관리**: ① 인덱스(README) 파일에 번호·제목·상태·날짜 한 줄씩 ② 상태 필터(accepted만 보기) ③ superseded는 링크로 연결([대체·폐기](#adr-superseded)) ④ 한 결정은 한 파일.
- **효과(Nygard)**: 결정이 이후 결정의 맥락이 되어 일종의 패턴 언어를 이룬다. 팀원이 바뀌어도 이유가 보이고, 프로젝트를 돌아가며 맡는 개발자가 맥락을 이해하는 데 도움이 됐다고 보고.
- **AI 에이전트 활용(일반 권고)**: 에이전트가 작업 전에 결정 로그를 읽게 해 "이미 기각된 안"을 되풀이 제안하지 않게 한다. [NOTES.md 패턴](#notes-md-pattern)이 진행 상황이라면 결정 로그는 영속적 이유 기록이다.

## 그림으로 보기
```mermaid
flowchart LR
    I["README 인덱스"] --> A["0001 …"]
    I --> B["0002 …"]
    I --> C["0003 superseded by 0012"]
    I --> D["…"]
    I --> E["0012 accepted"]
    C -.대체.-> E
```

## 예시
```
docs/decisions/
  README.md                 # 번호·제목·상태 표
  0001-record-architecture-decisions.md
  0002-use-postgresql-for-events.md
  0003-use-redis-for-sessions.md   # superseded by 0012
```
첫 ADR을 "ADR을 쓰기로 한다"는 결정으로 시작하는 관행이 있다(Nygard 계열 관행, 이 글에서 출처 미확인).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ADR | 결정 한 건의 기록 |
| 결정 로그 | ADR 전체 모음과 번호 체계 |
| 변경 이력(changelog) | 무엇이 바뀌었는지 — 왜는 ADR |
| [NOTES.md](#notes-md-pattern) | 작업 중 진행 상황 메모 |

## 더 읽을거리
- [ADR 개요](https://adr.github.io/) — 결정 로그 정의(열어서 읽음)
- [Nygard 2011](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — 번호·저장 위치(열어서 읽음)
