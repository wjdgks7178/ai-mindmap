# PoC와 운영의 간극

> 시연(PoC·파일럿)에서는 잘 되던 AI가 실제 업무 규모·워크플로·데이터 환경에서는 정착하지 못하는 현상.

## 쉽게 말하면
요리 대회에서 한 접시는 훌륭했는데, 식당에서 하루 300접시를 일정한 품질로 내는 건 다른 문제인 것과 같다. 재료 조달, 주방 동선, 위생 점검이 따라와야 한다. [Lighthill 보고서](#lighthill-report)의 "작은 문제에서만 통한다"는 비판의 현대판이다.

## 자세히
- **MIT NANDA 보고서 「The GenAI Divide」(2025)**: 기업 생성형 AI 파일럿의 95%가 초기 단계에서 정체해 규모 있는 도입에 이르지 못한다고 했다. 인터뷰 150건, 직원 설문 350명, 공개 도입 사례 300건 분석. 원인으로 통합 실패(파일럿이 겉돌고 실제 업무 흐름에 들어가지 못함)를 꼽았다. 외부 공급사·제휴로 들여온 도구의 성공률이 약 3분의 2, 사내 자체 개발은 약 3분의 1이라고 한다.
- **Informatica 조사(데이터 책임자 600명)**: AI 프로젝트의 38%만 운영에 투입, 67%의 기업은 생성형 AI 파일럿 절반 미만만 운영에 올렸다. 43%가 데이터 품질·준비 부족, 43%가 기술 성숙도 부족을 최대 장애로 꼽았다.
- **주의**: MIT 수치는 표본이 작고 자기 선택적이며 응답 기업이 실패율 공개를 꺼렸을 수 있어 정확한 값이라기보다 방향 지표다. 두 조사는 "성공"의 정의가 달라 직접 비교가 안 된다.
- **자주 거론되는 원인**: 데이터 품질([AI 데이터 품질](#data-quality-for-ai)), 업무 흐름 통합, 평가 기준 부재([평가 세트](#eval-set)), 비용·ROI 불확실([AI 도입 ROI](#ai-adoption-roi)).

## 그림으로 보기
```mermaid
flowchart LR
    P["PoC 성공"] --> G{"운영 조건 충족?"}
    G -- 데이터·통합·평가 부족 --> X["파일럿에서 정체"]
    G -- 충족 --> O["운영 도입"]
```

```mermaid
flowchart TB
    A["데이터 품질"] --> Y["운영 투입"]
    B["워크플로 통합"] --> Y
    C["평가 기준"] --> Y
    D["ROI 측정"] --> Y
```

## 예시
- 사내 문서 챗봇: 데모는 잘 답하지만 문서가 흩어져 있고 권한 체계 연동이 없어 운영에서 막힘.
- 교육: 파일럿 시작 전 "운영 전환 조건 5가지"를 합의하는 체크리스트 작성.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PoC | 가능성 검증용 시연 |
| 파일럿 | 제한된 실사용 시험 |
| 운영(프로덕션) | 규모·안정성·책임을 갖춘 정식 사용 |
| [하이프 사이클](#hype-cycle) | 기대 곡선. 이 글은 실행 단계 문제 |

## 더 읽을거리
- [MIT report: 95% of generative AI pilots at companies are failing (Fortune)](https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/) — 보고서 요약 보도.
- [Only a handful of generative AI projects make it into production (ITPro)](https://www.itpro.com/technology/artificial-intelligence/only-a-handful-of-generative-ai-projects-make-it-into-production-heres-why) — Informatica 조사 보도.
