# clarify·analyze·checklist

> Spec Kit의 세 보조 명령. **clarify**는 spec의 빈틈을 질문으로 메우고, **analyze**는 spec·plan·tasks의 불일치를 읽기 전용으로 점검하며, **checklist**는 "요구사항 글쓰기의 단위 테스트"를 만든다.

## 쉽게 말하면
건축 도면을 시공 전에 세 번 점검하는 것과 같다. 건축주에게 빠진 요구를 질문하고(clarify), 설계도·공정표·시방서가 서로 어긋나는지 대조하고(analyze), "도면에 비상구 위치가 적혀 있나?" 같은 체크 항목으로 도면 자체의 품질을 본다(checklist). 어느 것도 건물(코드)이 잘 지어졌는지는 보지 않는다.

## 자세히
Spec Kit 명령 템플릿 세 개를 직접 읽었다.
- **clarify (plan 전에)**: 활성 기능 spec의 빈틈을 찾아 **한 번에 한 질문**을 추천 답과 함께 묻는다. 객관식은 2~5개 선택지, 단답은 5단어 이내. 세션당 최대 5문항, 기술 스택 질문은 기능 명확성을 막을 때만. 살피는 범주는 기능 범위·도메인과 데이터 모델·UX 흐름·비기능 품질·연동·예외 처리·제약·용어·완료 신호·모호한 표현이며 각각 Clear/Partial/Missing으로 표시한다. 답은 `## Clarifications`의 `### Session YYYY-MM-DD`에 "Q → A"로 기록하고 해당 spec 절에도 반영해 모순된 옛 문장은 대체한다. `checklists/requirements.md`가 있으면 바뀐 항목만 다시 평가한다.
- **analyze (tasks 후, implement 전)**: `spec.md`·`plan.md`·`tasks.md`를 대조하는 **읽기 전용** 점검. 파일을 고치지 않고 보고서와 수정 제안만 내며 사용자 승인이 필요하다. 헌법([constitution](#speckit-constitution))과의 충돌은 자동으로 CRITICAL. 점검 항목: 중복, 모호(수치 없는 "빠른"·"안전한", TODO), 불충분 명세, 헌법 정합성, 커버리지 공백(과업 없는 요구·요구 없는 과업), 불일치(용어 표류·상충하는 기술 선택). 심각도 CRITICAL > HIGH > MEDIUM > LOW, 표는 50행 상한, 지표(요구·과업 수, 커버리지 %, 모호·중복·치명 이슈 수)를 낸다.
- **checklist**: "요구사항 글쓰기의 단위 테스트". 완전성·명확성·일관성·인수 기준·시나리오 커버리지·비기능 같은 범주로 항목을 만들고 [Gap]·[Ambiguity]·[Conflict]·[Assumption] 표시와 spec 절 인용을 붙인다(80% 이상 추적 참조 목표). `FEATURE_DIR/checklists/`에 `ux.md`·`api.md`·`security.md`처럼 저장하고 기존 파일에는 CHK016처럼 이어 붙인다. 체크박스는 검토자의 몫이며 에이전트는 자동으로 체크하지 않는다. 좋은 항목: "오류 응답 형식이 모든 실패 시나리오에 정의돼 있는가? [Completeness]". 나쁜 항목: "랜딩 페이지에 에피소드 카드 3개가 표시되는지 확인" 같은 구현 검증.
- **확인 못 한 것**: 메인 README는 clarify·analyze를 소개하지 않았고(`/speckit-` 접두 표기), 이번에 읽은 것은 템플릿 원문이다.

## 그림으로 보기
```mermaid
flowchart LR
  S["spec.md"] --> C["clarify<br/>질문 최대 5개"]
  C --> P["plan.md"]
  P --> T["tasks.md"]
  T --> A["analyze<br/>읽기 전용 점검"]
  A --> I["implement"]
  S -.-> K["checklist<br/>요구사항 품질"]
```

```mermaid
flowchart TB
  A["analyze 결과"] --> CR["CRITICAL<br/>헌법 위반·핵심 산출물 없음"]
  A --> HI["HIGH<br/>상충·검증 불가 기준"]
  A --> ME["MEDIUM<br/>용어 표류·비기능 누락"]
  A --> LO["LOW<br/>표현"]
```

## 예시
- spec에 "빠르게 로딩"이라고만 쓰여 있으면 clarify가 "목표 응답 시간은?"을 추천 답과 함께 묻고, analyze는 수치 없는 모호 표현으로 표시한다.
- checklist 항목 "속도 제한 요구가 구체 임계값으로 정량화돼 있는가? [Clarity]"는 요구 문서의 품질을 묻는다.

## 헷갈리는 것과 비교
| 명령 | 시점 | 대상 | 파일 수정 |
|---|---|---|---|
| clarify | plan 전 | spec | 함 (답 반영) |
| analyze | tasks 후 | spec·plan·tasks | 안 함 |
| checklist | 아무 때 | 요구사항 품질 | 새 파일 생성 |
| [산출물](#speckit-specify-plan-tasks-artifacts) | — | 이 명령들이 읽는 문서 |

## 더 읽을거리
- [clarify 템플릿](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md) — 직접 읽음.
- [analyze 템플릿](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/analyze.md) — 직접 읽음.
- [checklist 템플릿](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/checklist.md) — 직접 읽음.
