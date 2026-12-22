# 신뢰도 가중 ALS

> 암묵적 피드백(재생 횟수·구매 수)을 **선호(p: 0/1)** 와 **신뢰도(c = 1 + α·r)** 로 분리하고, 모든 사용자-아이템 쌍을 신뢰도로 가중해 ALS(교대 최소제곱)로 행렬 분해하는 Hu·Koren·Volinsky(2008)의 방법.

## 쉽게 말하면
관측하지 않은 항목은 "아마 싫어할 것"이지만 확신은 약하다(가중 1). 여러 번 소비한 항목은 "좋아한다"는 확신이 강하다(가중 큼). 이렇게 확신에 비례해 오차를 크게 반영한다.

## 자세히
(Hu, Koren & Volinsky, ICDM 2008, "Collaborative Filtering for Implicit Feedback Datasets")
- **선호와 신뢰도**: r_ui>0이면 p_ui=1, 아니면 0. 신뢰도 c_ui = 1 + α·r_ui. 관측이 없는 쌍도 최소 신뢰도 1로 모두 손실에 포함된다. 논문 실험에서 α=40이 잘 작동(데이터에 맞춰 조정).
- **손실**: Σ_{u,i} c_ui (p_ui − x_uᵀy_i)² + λ(Σ‖x_u‖² + Σ‖y_i‖²).
- **ALS**: Y를 고정하고 사용자별 x_u를 닫힌 해로, X를 고정하고 아이템별 y_i를 닫힌 해로 번갈아 푼다. 모든 쌍(m×n)을 다 돌면 느리므로, **YᵀY를 한 번만 계산**하고 관측 항목 부분(C^u−I)만 더하는 구조를 이용한다. 논문은 이로써 비용이 대략 관측 수와 선형이 된다고 설명(복잡도 세부는 논문 본문 확인).
- **비교(논문)**: 선호/신뢰도 분리 없이 원값 r을 바로 쓰는 모형보다 순위 지표가 좋았다(예: 평균 순위 8.93% → 8.56% 변화 서술, 정확한 표는 논문 참조).
- 로그 변환 변형도 제안: c = 1 + α·log(1 + r/ε).

## 그림으로 보기
```mermaid
flowchart LR
    R["관측값 r_ui"] --> P["선호 p = 1 if r>0"]
    R --> C["신뢰도 c = 1 + α·r"]
    P --> L["가중 최소제곱 손실"]
    C --> L --> A["ALS: X, Y 번갈아 갱신"]
```
```mermaid
flowchart TD
    A["YᵀY 한 번 계산"] --> B["사용자별: 관측 항목 항만 추가"] --> C["x_u 닫힌 해"]
```

## 예시
```python
import implicit
model = implicit.als.AlternatingLeastSquares(factors=64, regularization=0.01)
model.fit(user_item_confidence)   # 값에 α를 곱한 희소 행렬
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 신뢰도 가중 ALS | 모든 쌍에 신뢰도 가중 |
| 명시적 MF(평점) | 관측 평점만 손실 |
| [BPR](#bpr-loss) | 쌍별 순위 손실 |

## 더 읽을거리
- [Collaborative Filtering for Implicit Feedback Datasets (Hu 등, 2008)](http://yifanhu.net/PUB/cf.pdf) — c=1+αr, α=40, ALS.
