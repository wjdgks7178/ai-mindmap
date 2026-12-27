# 불규칙한 최근 결측 (ragged edge)

> 지표마다 발표 시점이 달라서, 가장 최근 구간으로 갈수록 데이터 표의 끝이 톱니처럼 들쭉날쭉하게 비는 현상.

## 쉽게 말하면
반 친구들이 숙제를 제출하는 표를 그려 보자. 부지런한 학생은 어제 것까지 냈고, 어떤 학생은 지난주 것까지, 어떤 학생은 한 달 전 것까지만 냈다. 표 오른쪽 끝이 일직선이 아니라 계단·톱니 모양이다. 이 표로 "반 전체의 지금 상태"를 추정해야 하는 것이 문제다. 한 칸이라도 비면 계산이 안 되는 방법은 쓸 수 없다.

## 자세히
(확인: 덴마크 국립은행 Economic Memo 2021년 3호, 영국은행 Macro Technical Paper No.2(2025.6)를 직접 읽음.)
- **원인**: 지표마다 [발표 지연](#publication-lag)이 다르다. 덴마크 논문 표 기준 PMI는 1일, 기업 심리는 -2일(기간 안에 발표), 실업률 30일, 고용 52일, GDP 45일.
- **영국은행의 예**: GDP 발표를 기준(0일)으로 월별 GDP 1·2개월째는 약 60일·30일 전, 설문 지표(PMI)는 약 110일·80일 전에 나온다. 즉 설문(soft) 자료가 공식(hard) 자료보다 훨씬 일찍 나온다. 발표 전 약 180일을 "발표 사이클"로 보고 새 자료가 올 때마다 나우캐스트를 갱신한다.
- **세 가지 대응**:
  1. **결측을 허용하는 모형**: 동적 요인 모형 + 칼만 필터는 값이 있는 칸만 써서 상태를 갱신한다. 덴마크 논문은 임의의 결측 패턴을 허용하는 최대우도 추정을 쓴다. → [동적 요인 모형](#dynamic-factor-model)
  2. **지표별로 따로 예측한 뒤 합치기**: 영국은행의 SC-MIDAS는 지표마다 MIDAS 회귀로 신호를 뽑고(직접 예측), 발표 시점이 어긋난 신호들을 "엇갈린 결합(staggered combination)"으로 합친다. → [MIDAS 회귀](#midas-regression)
  3. **있는 달만 평균, 미완성 표시**: 가장 단순한 방법([브리지 방정식](#bridge-equation)).
- **함께 고려할 것**: 첫 발표값이 나중에 고쳐지므로 평가할 때는 그 시점의 값(실시간 빈티지)을 써야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  subgraph T["발표 시점 (GDP 발표 전)"]
    A["PMI 설문<br/>약 110·80일 전"]
    B["월별 GDP<br/>약 60·30일 전"]
    C["분기 GDP<br/>0일"]
  end
  A --> N["나우캐스트<br/>새 자료마다 갱신"]
  B --> N
  N --> C
```
```mermaid
flowchart TD
  X["지표 표<br/>끝이 톱니 모양"] --> Y1["요인모형 + 칼만 필터<br/>빈칸 건너뜀"]
  X --> Y2["지표별 회귀 후<br/>결합"]
  X --> Y3["있는 달만 평균"]
```

## 예시
- 분기 중간 시점에는 설문 지표만 3개월 다 나왔고, 고용은 1개월, GDP 월별은 0개월일 수 있다. 모형은 그 상태 그대로 추정한다.
- 가상 사례: 주간 판매 보고서를 지역별로 다른 요일에 올려, 월요일 아침 본사 표는 3개 지역만 최신이다. 있는 것으로 전체를 추정한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ragged edge | 최근 구간에서 변수별로 결측 길이가 다른 구조적 결측 |
| 무작위 결측 | 중간 아무 데나 구멍이 나는 일반 결측(대체·삭제 대상) |
| [발표 지연과 수정](#publication-lag) | 원인(지연)과 별개 문제(수정) |
| [나우캐스팅](#nowcasting) | 이 문제를 풀어야 하는 대표 작업 |

## 더 읽을거리
- [Nowcasting at the Bank of England: a Staggered-Combination MIDAS approach (2025)](https://www.bankofengland.co.uk/-/media/boe/files/macro-technical-paper/2025/nowcasting-gdp-at-the-bank-of-england-a-staggered-combination-midas-approach.pdf) — 발표 사이클 그림과 결합 방식(직접 읽음).
- [A factor model approach to nowcasting Danish GDP (2021)](https://www.nationalbanken.dk/media/ldcif2l0/economic-memo-nr-3-2021.pdf) — 발표 지연 표와 결측 허용 추정(직접 읽음).
