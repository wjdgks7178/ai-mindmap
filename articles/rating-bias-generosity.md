# 평점 후함·박함

> 사용자마다 평점을 주는 습관이 다르다. 어떤 사람은 늘 후하고(4~5점), 어떤 사람은 늘 박하다(2~3점). 이 **사용자 편향(user bias)** 을 따로 떼어 내지 않으면 "취향 차이"와 "점수 습관 차이"가 뒤섞인다.

## 쉽게 말하면
같은 식당에 한 친구는 별 5개, 다른 친구는 별 3개를 줬다. 맛 평가가 달라서가 아니라 한 명은 원래 후하고 한 명은 원래 짜게 주기 때문일 수 있다. 점수를 "그 사람의 평소 점수보다 얼마나 높은가"로 바꾸면 비교가 공정해진다.

## 자세히
- **기본 분해(Koren·Bell·Volinsky, IEEE Computer 2009, 본문 직접 읽음)**: 평점은 사용자·아이템 *편향*과 *진짜 상호작용*의 합이다. 1차 근사 b_ui = μ + b_i + b_u. 전체 평균 μ, 아이템 편향 b_i(그 아이템이 평균보다 얼마나 높게/낮게 평가받는지), 사용자 편향 b_u(그 사용자가 평균보다 얼마나 후하거나 박한지). 논문 예: 전체 평균 3.7, 〈타이타닉〉 +0.5, 비판적인 사용자 Joe −0.3이면 Joe의 〈타이타닉〉 예상 평점은 3.9. 이어서 r̂_ui = μ + b_i + b_u + q_iᵀp_u로 확장해, 사용자·아이템 상호작용(qᵀp)만 요인 모델이 설명하게 한다. 이렇게 하면 각 성분이 자기 몫의 신호만 설명한다고 서술한다.
- **이웃 기반 CF에서의 보정**: 평점에서 사용자 평균을 빼는 평균 중심화(피어슨, [조정 코사인](#adjusted-cosine)). 제약 피어슨은 사용자 평균 대신 평점 척도 중간값을 쓴다([유의성 가중](#significance-weighting) 글 참고).
- **후함·박함이 만드는 문제**: ① 사용자 간 유사도가 점수 습관 때문에 왜곡 ② 평점을 라벨로 쓰는 모델이 "후한 사용자의 5점"을 과대 학습 ③ 평점 평가 지표(RMSE)가 습관 차이로 흔들림.
- **주의**: 평균은 평가 개수가 적은 사용자에서 불안정하다. 평균에도 축소(shrinkage)를 적용하는 것이 흔하다. 또한 후함은 시간·맥락에 따라 변할 수 있다(미확인 일반 관찰).

## 그림으로 보기
```mermaid
flowchart LR
  R["관측 평점 r_ui"] --> M["전체 평균 μ"]
  R --> BU["사용자 편향 b_u<br/>후함·박함"]
  R --> BI["아이템 편향 b_i<br/>인기·품질"]
  R --> X["상호작용 q·p<br/>진짜 취향"]
```
```mermaid
flowchart TD
  A["Joe: 평소 −0.3"] --> E["μ 3.7 + 0.5 − 0.3"]
  B["타이타닉: 평소 +0.5"] --> E
  E --> P["예상 3.9점"]
```

## 예시
```python
mu = ratings.mean()
b_u = ratings.groupby('user').mean() - mu
b_i = (ratings.sub(b_u.reindex(ratings.user).values)).groupby('item').mean() - mu
resid = r - (mu + b_u[u] + b_i[i])   # 이 잔차를 상호작용 모델이 학습
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 사용자 편향 | 후함·박함(사용자 고유 습관) |
| 아이템 편향 | 아이템이 평균보다 높게/낮게 평가받는 정도 |
| [사회적 바람직성 편향](#social-desirability-bias) | 남에게 보이려는 왜곡 응답 |
| [조정 코사인](#adjusted-cosine) | 사용자 평균을 빼서 유사도 계산 |

## 더 읽을거리
- [Koren, Bell, Volinsky — Matrix Factorization Techniques for Recommender Systems](https://datajobs.com/data-science-repo/Recommender-Systems-%5BNetflix%5D.pdf) — 편향 분해와 Joe·Titanic 예(직접 읽음).
- [Lathia, Computing Recommendations with CF](https://nlathia.github.io/papers/lathia_computingrecs08.pdf) — 평균 중심화·제약 피어슨 정리(직접 읽음).
