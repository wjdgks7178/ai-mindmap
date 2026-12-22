# 로지스틱 행렬 분해

> 암묵적 피드백에서 사용자가 아이템을 **선호할 확률**을 로지스틱 함수로 모델링하는 행렬 분해(Spotify, Johnson 2014). 제곱 오차 대신 확률적 우도를 최대화한다.

## 쉽게 말하면
"이 사람이 이 곡을 좋아할 확률 73%"처럼 0~1 확률로 답하는 모델이다. 들은 횟수가 많을수록 "좋아한다"는 관측을 여러 번 한 것처럼 취급한다.

## 자세히
(Johnson, "Logistic Matrix Factorization for Implicit Feedback Data", NIPS 2014 Workshop)
- **입력**: r_ui ≥ 0(상호작용 횟수, 실수 허용 — 클릭 가중·최근 재생 가중 가능). 0은 "싫어함"이 아니라 **몰랐을 수도 있다**는 뜻.
- **확률 모델**: p(선호 | x_u, y_i, β_u, β_i) = exp(x_u·y_iᵀ + β_u + β_i) / (1 + exp(…)) — 로지스틱 함수. 사용자·아이템 편향 β 포함.
- **신뢰도**: Hu 등([신뢰도 가중 ALS](#confidence-weighted-als))처럼 c = α·r_ui. 0이 아닌 항목은 c개의 양성 관측, 0은 음성 관측 하나로 취급. α↑이면 양성에, α↓이면 0 쪽에 비중. 로그 변환형 c = 1 + α·log(1 + r/ε)도 소개.
- **학습**: 교대 경사 상승(alternating gradient ascent)으로 로그 우도에서 L2 벌점을 뺀 목적을 최대화. 병렬화가 쉬워 Hadoop·Spark 규모로 확장 가능하다고 설명.
- **결과(저자 보고)**: Spotify 5만 사용자·상위 1만 아티스트 재생 횟수에서 Implicit MF(IMF)보다 우수하고 인기도 기준선보다 좋았다.
- 제곱 오차 대비 장점: 출력이 확률이라 해석·보정이 쉽다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    X["x_u · y_i + β_u + β_i"] --> S["로지스틱 함수"] --> P["선호 확률"]
    R["재생 횟수 r"] --> C["신뢰도 c = α·r"] --> L["로그 우도"]
    P --> L
```
```mermaid
flowchart TD
    A["제곱 오차 (IMF)"] --- B["로지스틱 우도 (Logistic MF)"]
```

## 예시
```python
p = 1 / (1 + np.exp(-(u @ i + b_u + b_i)))
loglik = alpha*r*np.log(p) + np.log(1 - p)      # 양성 α·r번, 음성 1번
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 로지스틱 MF | 확률 모델, 로그 우도 |
| [신뢰도 가중 ALS](#confidence-weighted-als) | 가중 제곱 오차 |
| [BPR](#bpr-loss) | 쌍별 순위 손실 |

## 더 읽을거리
- [Logistic Matrix Factorization for Implicit Feedback Data (Johnson, 2014)](https://web.stanford.edu/~rezab/nips2014workshop/submits/logmat.pdf) — 모델과 실험.
