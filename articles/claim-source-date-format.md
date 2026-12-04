# 주장·출처·날짜 형식

> 에이전트나 서브에이전트가 내놓는 모든 주장에 "무엇을 주장하는가·어디서 확인했는가·그 출처의 날짜가 언제인가"를 한 묶음으로 적게 하는 출력 형식. 검증과 병합을 쉽게 하고 낡은 정보를 가려낸다.

## 쉽게 말하면
논문 각주처럼 모든 문장 끝에 "출처와 발행일"을 붙이는 습관이다. 누가 어디서 본 말인지 알면 믿을지 말지 판단할 수 있고, 5년 전 자료인지도 한눈에 보인다. 출처 없는 문장은 일단 의심한다.

## 자세히
(출처: Anthropic Engineering "How we built our multi-agent research system", Anthropic 프롬프팅 모범 사례("Ground responses in quotes")를 열어 확인, 2026-12-04. 구체적 필드 구성은 이 글들의 원칙에서 이끈 제안이다.)
- **왜 필요한가**: 병렬 서브에이전트의 결과를 리드가 합칠 때 주장과 출처의 대응이 깨지면 환각 위험이 커진다([결과 병합 단계](#result-merge-step)). 출력 형식에서 출처를 강제하면 병합 시 대조가 쉽다.
- **인용 먼저(공식 가이드)**: 긴 문서 과제에서는 과제를 수행하기 전에 관련 부분을 먼저 인용하게 하면 Claude가 관련 내용에 집중한다([전체 종합형 과제](#whole-document-tasks)). 인용은 주장의 근거가 된다.
- **형식 예(제안)**: 주장 한 건당 `주장 | 근거(출처 URL 또는 문서·쪽) | 출처 날짜 | 신뢰도(직접 확인/2차 인용)`.
- **날짜의 의미**: AI·기술 정보는 빨리 낡는다. 출처 날짜가 있으면 낡은 자료를 걸러내거나 최신 자료와 충돌할 때 판정할 수 있다([낡은 문서 걸러내기](#stale-document-filtering)).
- **미확인과 함께**: 확인하지 못한 항목은 비워 두지 말고 "미확인"으로 표시한다([미확인 항목 필드](#not-found-field)). 모르는 것을 지어내는 대신 보류하게 하는 설계다([답 보류 vs 환각](#abstention-vs-hallucination)).
- **한계**: 출처를 적는다고 주장이 맞는 것은 아니다. 출처를 실제로 열어 읽었는지(직접 확인), 검색 결과의 요약만 봤는지를 구분해 표기하면 신뢰도 판단에 도움이 된다. 형식만 지키고 가짜 출처를 쓰는 위험도 있어 샘플 검증이 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
  C["주장"] --> S["출처"] --> D["출처 날짜"] --> T["신뢰도: 직접 확인 / 2차"]
```
```mermaid
flowchart TD
  A["서브에이전트 산출물: 주장+출처+날짜"] --> M["리드: 출처로 중복·모순 대조"]
  M --> F["최신·신뢰도 높은 근거 채택"]
```

## 예시
| 주장 | 출처 | 출처 날짜 | 확인 수준 |
|---|---|---|---|
| Opus 5.5는 task budget 베타 지원 | platform.claude.com/docs …/task-budgets | 2026-12 확인 | 직접 열어 확인 |
| 멀티 에이전트는 채팅 대비 토큰 약 15배 | Anthropic Engineering 글 | (글 게시일 확인 필요) | 직접 열어 확인 |

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 주장·출처·날짜 형식 | 출력의 구조 규칙 |
| [미확인 항목 필드](#not-found-field) | 확인 못 한 것의 명시 |
| [결과 병합 단계](#result-merge-step) | 이 형식을 활용해 합침 |
| [낡은 문서 걸러내기](#stale-document-filtering) | 날짜로 최신성을 판단 |

## 더 읽을거리
- [How we built our multi-agent research system (Anthropic)](https://www.anthropic.com/engineering/multi-agent-research-system) — 출력 형식 명세의 필요(열어서 확인).
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) — Ground responses in quotes(열어서 확인).
