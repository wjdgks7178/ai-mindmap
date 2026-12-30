# OWA 오차

> OWA(Overall Weighted Average)는 M4 예측 대회가 도입한 종합 점수로, sMAPE와 MASE를 각각 기준 방법(Naive2)의 값으로 나눈 뒤 절반씩 평균한다. 1보다 작으면 기준보다 낫다는 뜻이다.

## 쉽게 말하면
시험 점수를 비교할 때 과목마다 난이도가 다르면 점수를 그대로 더할 수 없다. 그래서 "기본 풀이법(나이브)을 쓰면 몇 점이었나"로 각 점수를 나눠 비율로 바꾼 뒤 두 과목 비율을 평균한다. 1.0이면 기본 풀이법과 같고, 0.8이면 기본보다 20% 낫다.

## 자세히
(확인: Haugsdal 외, "Persistence Initialization"(arXiv 2208.14236)의 지표 절과 표 2를 직접 읽음. M4 규모·MSIS 정보는 MDPI "Forecasting Principles from Experience with Forecasting Competitions"에서 읽음.)
- **sMAPE**: 시계열마다 `200/H · Σ |y − ŷ| / (|y| + |ŷ|)`를 구해 평균한 퍼센트 오차. 단위가 달라도 비교된다.
- **MASE**: 예측 오차의 절댓값 평균을 "계절 나이브(S 스텝 전 값을 그대로 예측)"의 학습구간 오차 평균으로 나눈 값. M4에서 S는 빈도별 상수(시간별 24, 월별 12 등).
- **OWA**: `OWA = ½ · ( sMAPE / sMAPE_Naive2 + MASE / MASE_Naive2 )`. Naive2는 계절성이 있으면 제거한 뒤 마지막 값을 이어 붙이고 계절성을 되돌리는 기준 방법이라 정의상 OWA = 1이다.
- **M4 규모**: 시계열 10만 개. 연·분기·월 시계열이 95%를 차지해 전체 점수를 좌우한다(월별만 48%).
- **결과 예(표 2, 전체 OWA)**: 대회 1위 0.821, 2위 0.838, 이후 연구 N-BEATS-180 0.795, 위 논문의 PI-Transformer 단일 모델 0.815·9개 앙상블 0.800. 격차가 0.01~0.03 수준이라 작아 보여도 순위가 갈린다.
- **한계**: 두 오차를 같은 비중으로 더하는 건 관습이다. sMAPE는 값이 0에 가까울 때 불안정하고, Naive2 기준에 의존한다. 예측 구간은 별도로 MSIS로 채점했다(MDPI 확인).

## 그림으로 보기
```mermaid
flowchart LR
  A["내 방법의 sMAPE"] --> D1["÷ Naive2의 sMAPE"]
  B["내 방법의 MASE"] --> D2["÷ Naive2의 MASE"]
  D1 --> M["두 비율의 평균"]
  D2 --> M
  M --> O["OWA<br/>1 미만이면 기준보다 우수"]
```
```mermaid
flowchart TD
  X["OWA 값"] --> L{"1과 비교"}
  L -->|"< 1"| G["Naive2보다 정확"]
  L -->|"= 1"| E["Naive2와 동급"]
  L -->|"> 1"| W["Naive2보다 부정확"]
```

## 예시
- 월별 매출 예측 모델의 OWA가 0.82라면 "계절 보정한 단순 이어 붙이기보다 약 18% 낫다"고 읽는다.
- 가상 사례: 교육 수요 예측 PoC에서 새 모델 OWA가 0.98이면, 복잡도를 감수할 만큼 나은지 의문을 갖는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| sMAPE | 퍼센트 오차. OWA의 절반 재료 |
| MASE | 나이브 대비 오차 배율. OWA의 나머지 절반 |
| OWA | 위 둘을 Naive2 기준 비율로 합친 점수 |
| [FFORMA 메타 학습](#fforma-meta-learning) | OWA를 직접 줄이도록 모델 가중치를 학습한 방법 |

## 더 읽을거리
- [Persistence Initialization (arXiv 2208.14236)](https://arxiv.org/pdf/2208.14236) — OWA·sMAPE·MASE 수식과 M4 OWA 표(직접 읽음).
- [Forecasting Principles from Experience with Forecasting Competitions (MDPI)](https://www.mdpi.com/2571-9394/3/1/10) — M4 규모와 OWA·MSIS 평가 설명(직접 읽음).
