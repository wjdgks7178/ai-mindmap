# 추천 딥러닝 재현성 문제

> 2019년 RecSys 연구가 보인 문제: 최상위 학회에 실린 신경망 추천 알고리즘 18개 중 **7개만** 재현됐고, 그중 6개는 잘 튜닝한 단순 방법에 졌다. 진보처럼 보인 것이 "약한 기준선" 때문이었다는 지적이다.

## 쉽게 말하면
신제품이 "기존 제품보다 훨씬 빠르다"고 광고하는데, 비교 대상 기존 제품을 설정도 안 맞춰 놓고 돌렸다면? 제대로 세팅한 옛 제품과 겨루면 별 차이가 없을 수 있다. 논문 속 "새 모델이 이겼다"도 비교 대상(기준선)을 대충 맞췄다면 믿기 어렵다.

## 자세히
- **연구**: Dacrema·Cremonesi·Jannach, "Are We Really Making Much Progress? A Worrying Analysis of Recent Neural Recommendation Approaches"(RecSys 2019, arXiv 1907.06902).
- **결과(초록 기준)**: 최상위 학회 신경망 top-n 추천 알고리즘 18개 중 **합리적 노력으로 재현된 것은 7개**. 그 7개 중 6개는 최근접 이웃·그래프 기반 같은 비교적 단순한 휴리스틱이 자주 이겼다. 나머지 1개는 기준선을 분명히 이겼지만, 잘 튜닝한 **비신경망 선형 순위 모델**을 일관되게 이기지는 못했다.
- **원인(저자 진단)**: 기준선 선택과 기준선의 부족한 최적화. 소위 "유령 진보(phantom progress)". 코드·데이터·기준선 하이퍼파라미터는 GitHub(MaurizioFD/RecSys2019_DeepLearning_Evaluation)에 공개됐다.
- **후속**: ACM TOIS 논문 "A Troubling Analysis of Reproducibility and Progress in Recommender Systems Research"(제목 확인, 초록은 열람 못 함)로 확장됐다.
- **실무 교훈(해석)**: 새 모델을 도입하기 전에 ① 같은 데이터·같은 분할에서 ② 단순 기준선(인기도, kNN, 선형 모델)을 충분히 튜닝해 ③ 같은 예산으로 비교한다. 개선폭이 작으면 운영 복잡도를 감수할 이유가 없다.

## 그림으로 보기
```mermaid
flowchart TD
    P["논문 18개"] --> R{"재현 가능?"}
    R -->|"7개"| C{"튜닝한 단순 기준선과 비교"}
    R -->|"11개"| X["재현 못 함"]
    C -->|"6개"| L["단순 방법이 자주 이김"]
    C -->|"1개"| W["기준선 이김<br/>단 튜닝한 선형 모델엔 불안정"]
```
```mermaid
flowchart LR
    W1["약한 기준선"] --> F["새 모델이 큰 폭으로 이긴 것처럼 보임"]
    W2["잘 튜닝한 기준선"] --> S["차이가 사라짐"]
```

## 예시
사내 추천 모델 교체 제안서에서 "딥러닝 모델이 +8%"라 해도, 비교 대상 kNN의 이웃 수·유사도 함수를 튜닝하지 않았다면 다시 해 본다. 같은 시간·같은 탐색 횟수를 두 쪽에 주는 것이 공정하다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 재현성(reproducibility) | 같은 코드·데이터로 같은 결과가 나오는가 |
| 일반화 | 다른 데이터에서도 통하는가 |
| [SVD 추천](#svd-for-recsys) | 단순하지만 강한 기준선 후보 계열 |

## 더 읽을거리
- [Are We Really Making Much Progress? (arXiv 1907.06902)](https://arxiv.org/abs/1907.06902) — 초록 확인.
- [A Troubling Analysis of Reproducibility and Progress in RecSys Research (ACM TOIS)](https://dl.acm.org/doi/abs/10.1145/3434185) — 후속 논문(접속 제한으로 본문 미열람).
