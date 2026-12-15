# 스킬 파일 버전 관리

> 스킬 파일 버전 관리는 에이전트의 지침을 담은 `SKILL.md`와 부속 파일을 **Git 같은 도구로 변경 이력을 남기며 관리**하는 일이다. 지침이 자동 최적화나 사람의 수정으로 바뀔 때 무엇이 언제 왜 바뀌었는지 추적하고 되돌릴 수 있게 한다.

## 쉽게 말하면
회사 업무 매뉴얼을 고칠 때마다 "개정 이력" 표에 날짜와 이유를 적는 것과 같다. 매뉴얼이 바뀐 뒤 직원들이 갑자기 실수를 하면 어느 개정이 문제인지 이력을 보고 이전 판으로 되돌린다.

## 자세히
Anthropic Agent Skills 개요 문서(2026-12-15 열람)에서 확인한 사실과 이 지도의 운영 제안을 구분해 적는다.
- **스킬의 구조(문서)**: 스킬은 `SKILL.md`(YAML 머리말 `name`, `description` 필수 + 본문 지침)가 든 디렉터리다. `name`은 소문자·숫자·하이픈 64자 이하, 예약어(`anthropic`, `claude`) 금지, `description`은 1,024자 이하이며 **무엇을 하고 언제 쓰는지**를 모두 담아야 한다. 추가 파일(`FORMS.md`, `REFERENCE.md`)과 `scripts/`를 둘 수 있다.
- **점진적 공개**: 1단계 메타데이터(스킬당 약 100토큰, 항상 로드), 2단계 `SKILL.md` 본문(트리거 시 5k토큰 미만), 3단계 부속 파일(필요할 때만).
- **어디에 두나**: Claude Code는 `~/.claude/skills/`(개인) 또는 `.claude/skills/`(프로젝트)에 파일로 둔다 — **Git으로 버전 관리하기 쉽다**. Messages API는 `/v1/skills`에 업로드하며 문서에 스킬 **버전**을 가져오는 엔드포인트(`GET /v1/skills/{skill_id}/versions/{version}/content`)가 언급된다(Foundry는 미지원). 표면 간 자동 동기화는 없다: claude.ai, API, Claude Code는 서로 별개로 관리한다.
- **운영 제안**(이 지도의 정리):
  1. 스킬 폴더를 Git 저장소에 두고 변경마다 커밋 메시지에 **이유와 근거 피드백**을 적는다.
  2. 자동 최적화([반성으로 지침 개선](#reflection-prompt-update))가 만든 변경은 사람이 diff를 검토한 뒤 병합한다.
  3. 변경 전후로 **고정 평가셋**을 돌려 회귀를 확인하고 결과를 커밋 설명에 붙인다.
  4. 표면별로 올라간 버전을 기록한다(API에 올린 버전, claude.ai에 올린 zip의 커밋).
  5. 신뢰할 수 있는 출처의 스킬만 쓴다. 외부 스킬은 모든 부속 파일(스크립트 포함)을 감사한다(문서 경고).
- 한계: 버전을 관리해도 "왜 좋아졌는지"는 평가로 확인해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  F["피드백·사람 수정"] --> E["SKILL.md 편집"]
  E --> D["diff 검토"]
  D --> T["평가셋 회귀 시험"]
  T --> C["커밋 + 이유"]
  C --> U["표면별 배포<br/>API·claude.ai·Claude Code"]
```
```mermaid
flowchart TD
  S["스킬 디렉터리"] --> M["SKILL.md: name·description + 지침"]
  S --> R["부속 .md"]
  S --> SC["scripts/"]
```

## 예시
```
git commit -m "skill(report-writer): 표 형식 지침 추가
이유: 지난주 평가 12건에서 '표로 보여 줘' 요청 누락
평가: 고정셋 40건 정확도 82% → 88%"
```
- 팀 공유: 프로젝트 `.claude/skills/`를 저장소에 커밋해 모두가 같은 판을 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스킬 파일 | 에이전트가 필요할 때 읽는 지침·자료 |
| 시스템 프롬프트 | 항상 컨텍스트에 있는 지침 |
| Git 이력 | 변경의 증거와 롤백 수단 |
| [반성으로 지침 개선](#reflection-prompt-update) | 지침을 고치는 방법, 이 노드는 그 변경을 관리하는 방법 |

## 더 읽을거리
- [Agent Skills (Anthropic 문서)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) — 구조·표면별 차이·보안.
- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) — 작성 가이드.
