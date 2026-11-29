# 사전 통보형 감사

> 알고리즘 감사 결과를 공개하기 전에 대상 기업에 구조화된 절차로 알려, 기업이 대응할 기회를 주는 방식이다. Gender Shades 후속 연구(Raji·Buolamwini, 2019)가 이 "구조화된 공개 절차"가 실제 개선으로 이어졌는지 추적했다.

## 쉽게 말하면
식당 위생 점검에서 결과를 신문에 싣기 전에 해당 식당에 먼저 알려 고칠 시간을 주는 것과 같다. 대신 고친 뒤에 다시 점검해 실제로 나아졌는지 확인하고, 알리지 않은 다른 식당과도 비교한다.

## 자세히
(Raji·Buolamwini, AIES 2019 "Actionable Auditing"의 MIT Media Lab 게재 초록을 직접 확인. 본문 PDF는 열지 못해 절차의 세부 일정·방식은 확인하지 못함.)
- **연구 질문**: 상용 AI의 편향 성능을 공개적으로 이름 붙여 알리면 실제로 얼마나 바뀌는가.
- **감사 설계**: 초록에 따르면 논문은 Gender Shades의 감사 설계와 "structured disclosure procedure"(구조화된 공개 절차)를 정리한다. 세부 절차는 이 글에서 확인하지 못했다.
- **대상 기업(IBM·Microsoft·Megvii/Face++)의 결과**: 원 감사 후 7개월 안에 세 기업 모두 새 API 버전을 냈다. 성별 격차와 피부색 격차가 모두 줄었고, 어두운 피부 여성 그룹의 오류가 17.7~30.4% 감소했다. 격차를 줄인 결과 PPB 전체 오류도 5.72~8.3% 줄었다.
- **비대상 기업(Amazon·Kairos)**: 통보 대상이 아니었고 전체 오류율 8.66%·6.60%, 어두운 피부 여성 오류율 31.37%·22.50%로 대상 기업보다 크게 뒤처졌다.
- **한계(제안)**: 통보형이 원인이라는 인과 증명은 아니다(대상 기업이 이미 개선 중이었을 수 있음). 통보 없이 공개하는 감사와의 비교 설계가 필요하다. 기업과의 대응 격차를 보려면 기업 공지도 함께 분석해야 한다(논문은 기업 커뮤니케이션 비교를 시도).
- **감사 실무 시사(제안)**: 기록 보존, 재평가 일정 합의, 공개 시점과 범위 사전 정의, 비대상 비교군 확보.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant A as 감사자
  participant C as 대상 기업
  participant P as 공개
  A->>C: 결과 사전 통보
  C->>C: API 개선
  A->>A: 재평가
  A->>P: 결과 공개와 변화 보고
```
```mermaid
flowchart TD
  T["통보 대상 3사"] --> I["7개월 내 모두 개선"]
  N["비대상 2사"] --> L["오류율 격차 큼"]
```

## 예시
- 사내 AI 도구 감사 시 담당 팀에 결과를 먼저 공유하고 개선 기간(예: 6주)을 둔 뒤 재측정하고 보고서에 변화량을 포함.
- 교육 활용: 통보 여부에 따라 개선 속도가 달라지는지 가상 사례로 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 사전 통보형 감사 | 공개 전에 알려 대응 기회를 줌 |
| 즉시 공개 감사 | 통보 없이 공개 |
| [알고리즘 감사](#algorithmic-audit) | 상위 개념 |

## 더 읽을거리
- [Actionable Auditing (MIT Media Lab 게재 페이지)](https://www.media.mit.edu/publications/actionable-auditing-investigating-the-impact-of-publicly-naming-biased-performance-results-of-commercial-ai-products/) — 초록과 서지 정보.
- [Gender Shades (PMLR 81)](https://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf) — 원 감사.
