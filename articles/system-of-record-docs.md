# 기록 시스템 docs/

> 저장소 안의 `docs/` 디렉터리를 **설계·계획·스펙·품질·기술 부채를 구조화해 둔 에이전트용 단일 진실 원천**으로 쓰는 방식이다. 짧은 AGENTS.md가 목차가 되어 여기로 안내한다.

## 쉽게 말하면
회사 공유 드라이브가 폴더 규칙 없이 뒤섞이면 신입은 길을 잃는다. "설계 / 진행 중인 계획 / 끝난 계획 / 제품 스펙" 폴더가 정리돼 있고 안내문이 한 장 있으면, 사람이든 AI든 필요한 문서를 바로 찾는다.

## 자세히
(출처: OpenAI "Harness engineering: leveraging Codex in an agent-first world", 2026-02-11. 사용자 지식 기반에 저장된 원문 raw를 열어 확인, 2026-12-04. 수치·구조는 OpenAI 팀의 자체 보고.)
- **원칙**: "저장소 지식을 기록 시스템(system of record)으로 만들었다." 거대한 한 파일은 컨텍스트를 잠식하고, 낡기 쉽고, 검증이 어렵다. 그래서 AGENTS.md(약 100줄)는 **목차**이고 지식 기반은 구조화된 `docs/`에 있다.
- **글이 보여 준 구조**: `AGENTS.md`, `ARCHITECTURE.md`, `docs/` 아래 `design-docs/`(색인·핵심 신념), `exec-plans/`(`active/`, `completed/`, `tech-debt-tracker.md`), `generated/`(DB 스키마), `product-specs/`, `references/`(외부 라이브러리 요약 llms.txt), 그리고 DESIGN·FRONTEND·PLANS·PRODUCT_SENSE·QUALITY_SCORE·RELIABILITY·SECURITY 문서.
- **계획도 1급 산출물**: 작은 변경은 가벼운 임시 계획을, 복잡한 일은 진행·결정 로그가 있는 **실행 계획**을 저장소에 커밋한다. 활성·완료 계획과 기술 부채가 모두 버전 관리되어 에이전트가 외부 맥락 없이 일할 수 있다.
- **품질 문서**: 제품 도메인·아키텍처 계층을 등급으로 채점해 격차를 시간에 따라 추적한다.
- **점진적 공개**: 에이전트가 작고 안정적인 진입점에서 시작해 어디를 볼지 배운다.
- **유지**: 린터·CI와 "doc-gardening" 에이전트가 최신성을 지킨다([문서 최신성 린트](#docs-freshness-lint)).

## 그림으로 보기
```mermaid
flowchart TD
  A["AGENTS.md 목차 약 100줄"] --> D["docs/ 기록 시스템"]
  D --> D1["design-docs"]
  D --> D2["exec-plans active·completed"]
  D --> D3["product-specs"]
  D --> D4["references·generated"]
  D --> D5["QUALITY_SCORE·tech-debt"]
```
```mermaid
flowchart LR
  P["채팅·머릿속 합의"] -->|"문서화"| R["docs/에 커밋"] --> E["에이전트가 발견·사용"]
```

## 예시
```
AGENTS.md (일부)
- 아키텍처 지도: ARCHITECTURE.md
- 진행 중 계획: docs/exec-plans/active/
- 보안 규칙: docs/SECURITY.md
- 외부 라이브러리 요약: docs/references/
```
- 업무: 팀 위키 대신 저장소에 스펙·결정 기록을 두어 AI 비서가 같은 문서를 읽게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기록 시스템 docs/ | 상세 지식의 보관소 |
| [AGENTS.md는 목차](#agents-md-as-map) | 항상 로드되는 짧은 안내 |
| 팀 위키·채팅 | 에이전트가 못 보는 외부 지식 |
| [암묵지를 저장소로](#tacit-knowledge-to-repo) | 보관소로 옮기는 행동 |

## 더 읽을거리
- [Harness engineering (OpenAI)](https://openai.com/index/harness-engineering/) — 저장소 지식 구조(원문 확인).
