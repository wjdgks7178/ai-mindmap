# 후보 샘플링과 중요도 보정

> 수백만 개 아이템을 분류하는 소프트맥스를 매번 전부 계산하지 않고 **몇 천 개 음성만 표본으로 뽑아** 학습하되, 표집 때문에 생긴 편향을 **중요도 가중치로 보정**하는 기법.

## 쉽게 말하면
전교생 1,000만 명 중 한 명을 맞히는 시험을 매번 전 명단과 대조하면 너무 오래 걸린다. 그래서 정답과 함께 무작위 몇 천 명만 뽑아 비교하되, "뽑힐 확률이 높은 사람은 덜 세게 반영"해 균형을 맞춘다.

## 자세히
(Covington 등, "Deep Neural Networks for YouTube Recommendations", RecSys 2016)
- **문제**: 추천을 **극단적 다중 분류**(수백만 클래스 = 영상)로 보면 소프트맥스 비용이 크다.
- **방법**: 배경 분포에서 음성 클래스를 뽑는 **후보 샘플링**(candidate sampling)을 하고, 표집을 **중요도 가중치**로 보정한다. 예제마다 정답 라벨과 뽑힌 음성 클래스에 대해 교차 엔트로피를 최소화한다.
- **효과**: 수천 개 음성을 뽑아 전통 소프트맥스 대비 **100배 이상 속도 향상**. 계층적 소프트맥스는 대안이지만 논문에서는 택하지 않았다.
- **서빙**: 사용자 벡터와 영상 벡터의 근사 최근접 이웃 검색으로 수백 개 후보를 만든다.
- 음성 표집 일반론은 [균등 vs 인기도 표집](#uniform-vs-popularity-sampling)과 연결된다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    T["정답 영상"] --> L["교차 엔트로피"]
    S["표집한 음성 수천 개"] --> W["중요도 가중치로 보정"] --> L
```
```mermaid
flowchart TD
    A["전체 소프트맥스: 수백만 클래스 계산"] --> B["후보 샘플링: 수천 개만 계산, 100배 이상 빠름"]
```

## 예시
TensorFlow의 `tf.nn.sampled_softmax_loss`처럼 정답 클래스와 표본 음성만으로 손실을 계산하는 API가 이 아이디어를 구현한다(일반 지식, 해석).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 후보 샘플링 | 음성 일부만 + 보정 |
| 전체 소프트맥스 | 모든 클래스 계산(느림) |
| 계층적 소프트맥스 | 트리 구조로 근사 |
| [BPR](#bpr-pairwise-assumption) | 쌍별 랭킹 손실 |

## 더 읽을거리
- [Deep Neural Networks for YouTube Recommendations (RecSys 2016)](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/45530.pdf) — 3.1절 Efficient Extreme Multiclass.
