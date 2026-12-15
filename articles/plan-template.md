# 계획 문서 템플릿

> **실행 계획(ExecPlan) 템플릿**은 코딩 에이전트가 **몇 시간짜리 복잡한 작업을 한 번의 지시로 끝까지 수행**하도록 돕는 자기 완결적 설계 문서의 양식이다. OpenAI 쿡북의 `PLANS.md`가 대표적이다.

## 쉽게 말하면
외부 이삿짐센터 직원이 처음 와도 그 문서만 읽으면 이사를 끝낼 수 있게 쓴 **작업 지시서**다. 어떤 방이 어디고(맥락), 무슨 순서로(계획), 끝났는지 어떻게 보는지(검증)가 다 적혀 있고, 작업하며 계속 고쳐 쓴다.

## 자세히
(OpenAI Cookbook "Using PLANS.md for multi-hour problem solving" 확인 — 예시 문서가 7시간 이상 단일 프롬프트 작업을 가능하게 했다는 설명은 쿡북 소개 기준)
- **구성**: 프로젝트의 `AGENTS.md`가 "복잡한 기능·큰 리팩터링엔 ExecPlan을 쓰라"고 알리고, 저장소의 `PLANS.md`가 양식을 정한다.
- **필수 섹션**(템플릿)
  1. **Purpose / Big Picture**: 변경 후 사용자가 무엇을 할 수 있고 어떻게 확인하는지.
  2. **Progress**: 유일하게 체크박스를 쓰는 섹션, 시각 기록, 부분 완료는 "완료/남음"으로 분리.
  3. **Surprises & Discoveries**: 뜻밖의 동작과 짧은 증거(테스트 출력).
  4. **Decision Log**: 결정·이유·날짜·작성자.
  5. **Outcomes & Retrospective**: 목적 대비 결과, 격차, 교훈.
  6. **Context and Orientation**: 현재 저장소 상태, 핵심 파일을 전체 경로로, 낯선 용어 정의.
  7. **Plan of Work**: 편집 순서를 산문으로, 파일과 위치 명시.
  8. **Concrete Steps**: 정확한 명령, 작업 디렉터리, 예상 출력.
  9. **Validation and Acceptance**: 관찰 가능한 동작, 입력·출력, 변경 전 실패/후 통과하는 테스트.
  10. **Idempotence and Recovery**: 반복해도 안전한 단계, 재시도·롤백 방법.
  11. **Artifacts and Notes**: 성공의 증거(로그·diff).
  12. **Interfaces and Dependencies**: 있어야 할 라이브러리·함수·타입 시그니처.
- **자기 완결 규칙**: 작업 트리와 계획 파일만으로 초보자가 따라 할 수 있어야 하고, 외부 블로그·문서를 인용하지 않으며 필요한 지식은 **자기 말로** 적는다. 전문 용어는 평이하게 정의.
- **살아 있는 문서**: 멈출 때마다 Progress와 나머지 섹션을 갱신, 결정은 항상 Decision Log에, 수정할 때마다 하단에 개정 이유를 적는다.
- **형식**: 하나의 `md` 코드 블록, 서술 중심, 체크리스트는 Progress만.
- OpenAI 하네스 글에서는 계획을 **저장소에 두는 1급 산출물**로 본다. → [실행 계획 문서](#exec-plans)

## 그림으로 보기
```mermaid
flowchart TD
  P["ExecPlan"] --> A["목적·맥락"]
  P --> B["작업 계획·구체 단계"]
  P --> C["검증·수락 기준"]
  P --> D["살아 있는 기록: Progress·Decision Log·Surprises"]
```
```mermaid
flowchart LR
  S["AGENTS.md: 복잡한 작업엔 ExecPlan"] --> W["에이전트가 PLANS.md대로 계획 작성"]
  W --> X["구현하며 계획 갱신"]
  X --> R["회고 작성"]
```

## 예시
```markdown
## Purpose / Big Picture
로그인 후 장바구니가 유지된다. `npm test -- cart`가 통과하고 브라우저에서 새로고침해도 담긴 상품이 남는다.
## Progress
- [x] (2026-12-15 10:20) 세션 저장소 인터페이스 작성
- [ ] 장바구니 API 연결 (남음: 삭제 엔드포인트)
## Decision Log
- 장바구니는 서버 저장. 이유: 기기 간 유지. (2026-12-15, 에이전트)
```
- 프롬프트 예: "이 기능은 PLANS.md 양식으로 ExecPlan을 먼저 쓰고, 내 확인 뒤 구현해라."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ExecPlan | 길고 자기 완결적인 살아 있는 설계·실행 문서 |
| 할 일 목록 | 항목만 나열, 맥락·결정 없음 |
| [인수인계 파일](#handoff-file-format) | 세션 간 상태 전달 |
| [실행 계획 문서](#exec-plans) | 상위 개념 |

## 더 읽을거리
- [Using PLANS.md for multi-hour problem solving (OpenAI Cookbook)](https://developers.openai.com/cookbook/articles/codex_exec_plans) — 템플릿 원문.
- [Harness engineering (OpenAI)](https://openai.com/index/harness-engineering/) — 계획을 저장소 산출물로 관리.
