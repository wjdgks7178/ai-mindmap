# 라벨 섞기 널 기준선

> 민감 속성 열(예: 성별) 값을 무작위로 섞은 뒤 같은 방식으로 예측해 보고, 그때 나오는 AUC 분포를 "우연 수준 기준선"으로 삼는 시험. 실제 AUC가 이 분포 밖에 있어야 대리 변수가 있다고 말할 수 있다.

## 쉽게 말하면
주사위를 던져 맞히기 게임을 100번 해도 가끔 운 좋게 많이 맞힌다. 먼저 "정답을 일부러 뒤섞은 상태"에서 점수가 어디까지 나오는지 재 보고, 진짜 점수가 그보다 확실히 높을 때만 "실력(신호)이 있다"고 인정하는 방식이다.

## 자세히
(scikit-learn 문서 "Test with permutations the significance of a classification score" 검색 요약과 내가 직접 돌린 실험.)
- **원리(scikit-learn 문서)**: `permutation_test_score`는 특성은 그대로 두고 라벨만 섞은 데이터로 점수를 1000번(기본값) 계산해 귀무 분포를 만들고, 원래 점수보다 높은 순열의 비율을 경험적 p값으로 낸다. 점수 지표는 `scoring`으로 정하며 AUC는 `scoring="roc_auc"`.
- **프록시 점검에서의 쓰임(제안)**: 특성 X로 민감 속성 s를 맞히는 분류기의 교차검증 AUC가 0.5 근처가 아니면 X에 s의 대리 정보가 있다는 신호다. 섞기 기준선은 "0.5에서 얼마나 떨어져야 의미 있는가"를 표본 크기에 맞춰 알려 준다.
- **직접 실험**(n=400, 특성 5개, 로지스틱 회귀, 5겹 교차검증 AUC, 순열 200회, 시드 고정):
  | 상황 | 실제 AUC | 섞기 AUC 평균 | 표준편차 | 최대 | p값 |
  |---|---|---|---|---|---|
  | 특성 1개에 약한 신호(평균 +0.8 이동) | 0.703 | 0.500 | 0.043 | 0.587 | 0.005 |
  | 신호 없는 무작위 특성 | 0.544 | 0.500 | 0.043 | 0.595 | 0.164 |
  신호 없는 경우에도 AUC가 0.544로 0.5보다 높게 나왔지만 섞기 분포 안이다. "0.5보다 크다"만으로 프록시라 부르면 안 된다는 뜻이다.
- **주의(문서)**: 이 시험은 구조가 약해도 낮은 p값을 낼 수 있다는 지적이 문서에 인용돼 있다(Ojala & Garriga). 표본이 크면 아주 약한 신호도 유의해지므로 p값과 함께 **AUC 크기와 효과**를 본다. 문서는 불균형 클래스나 공정성 감사 맥락은 다루지 않는다.
- 섞을 때 열 전체를 섞고, 교차검증 안에서 같은 방식으로 반복해야 누출이 없다(제안).

## 그림으로 보기
```mermaid
flowchart LR
  X["특성 X"] --> M["분류기"]
  S["민감 속성 s"] --> M
  M --> A["실제 AUC"]
  S --> SH["s 섞기"]
  SH --> M2["같은 분류기"]
  X --> M2
  M2 --> N["섞기 AUC 분포"]
  A --> C["비교"]
  N --> C
```
```mermaid
flowchart TD
  C["실제 AUC가 섞기 분포 밖?"] -->|예| P["프록시 의심. 효과 크기 확인"]
  C -->|아니오| Q["우연 수준과 구분 안 됨"]
```

## 예시
```python
from sklearn.model_selection import permutation_test_score
from sklearn.linear_model import LogisticRegression
score, perm, p = permutation_test_score(
    LogisticRegression(), X, s, cv=5,
    scoring="roc_auc", n_permutations=200, random_state=0)
```
- 우편번호·직업 같은 열이 성별의 대리 변수인지 점검할 때 실제 AUC와 섞기 분포를 함께 보고한다.
- 교육: 신호 없는 데이터로 실험해, AUC 0.54가 "우연"인지 직접 확인하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 섞기 기준선 | 우연 수준 AUC 분포를 만들어 비교 |
| AUC 0.5 | 이론상 무작위 수준. 표본이 작으면 실제 값이 흔들림 |
| [대리 변수 제거와 성능 손실](#proxy-feature-removal-tradeoff) | 프록시를 찾은 뒤 어떻게 할지 |
| p값 | 우연일 확률의 척도. 효과 크기와 별개 |

## 더 읽을거리
- [scikit-learn: Test with permutations the significance of a classification score](https://scikit-learn.org/stable/auto_examples/model_selection/plot_permutation_tests_for_classification.html) — 순열 검정과 p값 정의(검색 결과 요약으로 확인, 페이지 전문은 열지 않음).
