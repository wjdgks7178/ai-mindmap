# 사후층화 가중치

> 데이터를 모은 뒤, 집단별 비율이 기준 모집단과 다르면 **(모집단 비율) ÷ (표본 비율)**을 집단별 가중치로 곱해 표본이 모집단처럼 보이게 맞추는 보정.

## 쉽게 말하면
반 투표 결과에 남학생 80명, 여학생 20명이 참여했는데 실제 반은 5:5라고 하자. 여학생 한 표를 더 크게, 남학생 한 표를 작게 세어 5:5로 맞춰 집계한다. 대신 여학생 20명의 의견이 결과를 크게 좌우하게 된다.

## 자세히
(카네기멜런대 Junker의 강의 노트 "Post-Stratification Challenges"를 열어 공식을 확인했고, 나머지 한계는 검색된 survey-methods 요약에서 가져왔다. 숫자 예는 내가 계산한 값.)
- **공식(강의 노트)**: weight = (population proportion) / (sample proportion). 이 범주를 post-strata, 가중치를 post-stratification weights라 부른다. 이미 설계 가중치(1/선택확률)가 있으면 곱해 최종 가중치를 만든다(WFP 안내 요지).
- **직접 계산**: 표본 100건 중 남 80·여 20, 모집단은 5:5. 가중치는 남 0.625, 여 2.5. 모델 정확도가 남 80%·여 60%라면 가중 전 정확도 76%, 가중 후 70%. 모집단 기준으로 보면 76%는 과대평가다. 대신 가중 표본의 유효 크기는 64([Kish n_eff](#kish-effective-sample-size)).
- **위험(검색 요약)**: ① 표본이 아주 적은 층도 같은 비중으로 취급되어 추정이 불안정(극단 가중치) ② 빈 층은 가중치를 못 만든다 ③ 해결책: 가중치 상한 자르기(trimming, 합이 표본 크기가 되게 재조정), 칸 병합(cell collapsing). 병합은 분산을 줄일 수 있지만 편향을 늘릴 수 있다. 베이지안·모형 기반 평활도 쓰지만 편향이 생길 수 있다. 구체적 상한값은 확인하지 못했다.
- **한계(제안)**: 층 안에서도 응답자와 비응답자가 다르면 보정되지 않는다. 층 구분 기준(성별·연령 등)이 결과와 관련 있어야 효과가 있다.
- AI 평가에서의 쓰임: 테스트셋의 집단 비율이 실제 사용자 비율과 다를 때, 집단별 성능을 사용자 비율로 가중해 "실제 환경 성능"을 추정한다([가중 vs 비가중 지표](#weighted-vs-unweighted-metrics)).

## 그림으로 보기
```mermaid
flowchart LR
  S["표본 비율"] --> W["가중치 = 모집단 비율 ÷ 표본 비율"]
  P["모집단 비율"] --> W
  W --> E["가중 평균 계산"]
```
```mermaid
flowchart TD
  A["집단 표본 적음"] --> B["가중치 큼"]
  B --> C["결과 불안정"]
  C --> D["자르기 또는 칸 병합"]
```

## 예시
```python
pop = {"M": .5, "F": .5}; n = {"M": 80, "F": 20}
w = {g: pop[g] / (n[g] / 100) for g in pop}   # {'M': 0.625, 'F': 2.5}
```
- 설문 응답자 중 20대가 많으면 연령별 가중치로 전 연령 평균을 추정한다.
- 교육: 가중치를 직접 손으로 계산하게 하고, 가중 전후 평균 차이를 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 사후층화 | 수집 후 비율을 맞춤 |
| 층화추출 | 수집 전에 층별로 뽑음 |
| [Kish 유효 표본 크기](#kish-effective-sample-size) | 가중치의 대가(정밀도 손실)를 재는 값 |
| [칸 병합](#cell-merge-for-sample-size) | 작은 층을 합쳐 가중치를 안정화 |

## 더 읽을거리
- [CMU 36-303: Post-Stratification Challenges (Junker)](https://www.stat.cmu.edu/~brian/303-2012-full/week11/post-stratification-challenges.pdf) — 공식과 장단점, 빈 층 처리.
- [Statistics Canada: Cell collapsing in poststratification](https://www150.statcan.gc.ca/n1/en/catalogue/12-001-X200700210491) — 칸 병합(검색 결과로 제목만 확인).
- [arXiv 1606.07228: highly variable post-stratification weights](https://arxiv.org/pdf/1606.07228) — 가중치 변동이 클 때의 추정(검색 결과로 제목·요약만 확인).
