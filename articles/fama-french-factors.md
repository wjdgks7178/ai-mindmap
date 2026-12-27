# Fama-French 요인 모형

> 주식 수익률을 시장 전체의 움직임 하나(CAPM)가 아니라 시장·기업 규모·가치(장부가/시가) 등 여러 "요인"으로 설명하는 모형. 소형주와 가치주가 CAPM 예측보다 더 번 현상을 설명하려고 나왔다.

## 쉽게 말하면
학생 성적을 "전체 학교 수준" 하나로만 설명하면 부족하다. 학교 수준에 더해 "학급 크기"와 "교사 경력"을 넣으면 개별 학생 성적이 훨씬 잘 설명된다. 주식도 시장 전체 움직임에 더해 "회사가 작은가", "싸게 거래되는 가치주인가"를 요인으로 넣으면 수익률 차이가 더 잘 설명된다.

## 자세히
(확인: Kenneth French 데이터 라이브러리 "Fama/French Factors" 페이지의 세 요인 설명을 직접 읽음. 모형의 역사 설명은 Wikipedia EMH 문서의 관련 대목을 참고. RMW·CMA 정의는 페이지에 없어 확인하지 못했다.)
- **배경**: 1989년 Gibbons·Ross·Shanken이 CAPM을 기각하자 연구가 다요인 모형으로 이동했고, 소형주와 고 장부가-시가(가치) 주식이 CAPM 예측보다 높은 수익을 냈다는 이상 현상이 계기가 됐다(Wikipedia EMH 문서).
- **요인 정의(French 라이브러리)**:
  - **Mkt-RF**: 미국 상장 기업(NYSE·AMEX·NASDAQ, 보통주) 가치가중 수익률에서 1개월 단기국채 수익률을 뺀 시장 초과수익.
  - **SMB(Small Minus Big)**: 소형주 3개 포트폴리오(소형 가치·중립·성장) 평균 − 대형주 3개 포트폴리오 평균.
  - **HML(High Minus Low)**: 가치 2개(소형·대형 가치) 평균 − 성장 2개(소형·대형 성장) 평균.
  - SMB·HML은 규모 × 장부가-시가비율로 만든 6개의 가치가중 포트폴리오에서 나온다. 매년 7월에 재구성한다.
- **데이터**: 페이지 기준 일별 1926-07-01부터 2026-10-31까지, 월별 1926-07~2026-10, 연별 1927~2025.
- **쓰는 법**: 어떤 펀드 수익률을 `수익률 − 무위험수익률 = α + β₁·Mkt-RF + β₂·SMB + β₃·HML + 오차`로 회귀한다. α가 크게 남으면 요인으로 설명되지 않는 초과수익이다. 이 회귀가 [선형 회귀](#linear-regression)의 대표 금융 응용이다.
- **한계**: 요인 자체가 "위험 보상"인지 "행동적 오류"인지는 논쟁이다([행동재무학](#behavioral-finance)). 검정은 결합가설 문제를 안는다([결합가설 문제](#joint-hypothesis-problem)).

## 그림으로 보기
```mermaid
flowchart LR
  M["시장 초과수익<br/>Mkt-RF"] --> R["주식·펀드 초과수익"]
  S["규모 SMB<br/>소형 − 대형"] --> R
  H["가치 HML<br/>가치 − 성장"] --> R
  R --> A["남는 α<br/>설명 안 되는 수익"]
```
```mermaid
flowchart TD
  P["6개 포트폴리오<br/>규모 × 가치"] --> SMB["SMB"]
  P --> HML["HML"]
```

## 예시
- 어떤 펀드가 시장을 이겼다고 광고할 때, Fama-French 3요인 회귀로 "소형 가치주를 많이 들고 있었을 뿐인지" 확인한다.
- 가상 사례: 팀이 AI 종목 선별 모델의 수익률을 평가하며, 모델의 α가 요인 노출을 빼고도 남는지 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CAPM | 시장 요인 하나로 설명 |
| Fama-French | 시장 + 규모 + 가치(후에 수익성·투자 요인 추가) |
| [효율성 세 형태](#emh-weak-semistrong-strong) | 요인 이상 현상은 준강형 효율성 논쟁의 증거 |
| 알파(α) | 요인으로 설명 안 된 초과수익 |

## 더 읽을거리
- [Fama/French Factors (Kenneth French Data Library)](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors.html) — 요인 정의와 데이터 범위(직접 읽음).
- [Efficient-market hypothesis (Wikipedia)](https://en.wikipedia.org/wiki/Efficient-market_hypothesis) — CAPM 기각과 다요인 모형으로의 이동(직접 읽음).
