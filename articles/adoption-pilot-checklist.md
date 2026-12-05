# 도입 파일럿 점검표

> AI 파일럿을 시작하기 전에 성공 지표·데이터 준비·사람의 감독·종료 기준을 정해 두는 질문 목록. 과열된 기대 속에서도 판단 기준을 지키는 도구.

## 쉽게 말하면
등산 전 체크리스트(날씨, 물, 하산 시각)와 같다. 정상에 못 올라도 "몇 시에 내려온다"를 미리 정해 두면 위험해지지 않는다. 파일럿도 "어떤 결과가 나오면 확대·축소·중단할지"를 처음에 정한다.

## 자세히
여러 실무 가이드(LogRocket, Databricks, MetaCTO, Great Learning, National CIO Review 등)가 공통으로 말하는 항목이다.
- **성공 지표**: 시작 전에 측정 가능한 기준과 기준선을 정한다. 예: 수작업 입력 시간 20% 감소, 예측 정확도 10% 향상. "사용자가 좋아한다"는 신호일 뿐 운영 전환 기준이 아니다.
- **데이터 준비**: 품질·거버넌스·계보를 초기에 점검. 승인된 출처, 최신성 요건, 제한 필드, 결측 시 동작을 명시한다. 파일럿과 운영 사이 정체의 흔한 원인이 거버넌스·데이터 품질·평가 엄밀성·인프라 준비 부족이다.
- **사람의 감독**: 명목이 아니라 실제로 작동해야 한다. 검토할 시간·기준·화면이 없으면 검토가 아니다. AI가 처리한 결정 비율과 사람이 뒤집은 비율을 기록하고, 뒤집힌 비율은 실패가 아닌 데이터로 본다. 시스템 소유자, 감사 기록, 편향·보안·개인정보·규제 위험 절차를 포함.
- **종료 기준**: 확대·축소·연장·중단의 임계치를 시작 전에 합의. 허용 불가 결과와 실험의 한계도 함께. 차단 요인 기록부(내용·영향·담당자·다음 조치·목표일·에스컬레이션 시점)를 둔다.
- **실패 모드 시험**: 상류 데이터 장애, 부주의한 입력, 학습 데이터에 드문 사례를 규모 확대 전에 점검.
- **참고 프레임워크**: [NIST AI RMF](#nist-ai-rmf), ISO/IEC 42001, [EU AI Act](#eu-ai-act).
- 한계: 위 내용은 가이드 모음의 공통 분모이며 단일 표준이 아니다.

## 그림으로 보기
```mermaid
flowchart LR
    S["지표·기준선"] --> D["데이터 준비"] --> H["사람 감독 설계"] --> X["종료 기준 합의"] --> P["파일럿 시작"]
```

```mermaid
flowchart TB
    R["파일럿 결과"] --> A["확대"]
    R --> B["축소"]
    R --> C["연장"]
    R --> E["중단"]
```

## 예시
- 고객 문의 요약 파일럿: "상담원당 처리 시간 15% 감소, 오류 신고 2% 미만, 한 분기 뒤 판단" 같은 기준을 시작 전에 문서화.
- 교육: 사례 시나리오를 주고 교육생이 점검표 5항목을 채워 보는 활동.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 도입 파일럿 점검표 | 시작 전 판단 기준 목록 |
| [PoC와 운영의 간극](#poc-to-production-gap) | 점검 없이 시작할 때 생기는 문제 |
| [AI 도입 ROI](#ai-adoption-roi) | 성과를 돈으로 환산하는 계산 |

## 더 읽을거리
- [AI Agent Pilot Requirements (MetaCTO)](https://www.metacto.com/blogs/ai-agent-pilot-requirements-scope-data-success-metrics-and-exit-criteria) — 범위·데이터·지표·종료 기준.
- [AI pilot to production (LogRocket)](https://blog.logrocket.com/product-management/ai-pilot-to-production/) — 전환 점검.
- [Revise, scale, or retire (GovTech)](https://www.govtech.com/voices/the-question-to-ask-after-an-ai-pilot-revise-scale-or-retire) — 파일럿 후 판단.
