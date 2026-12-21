# 네거티브 샘플링

> 클릭·구매 같은 **긍정 기록만 있는 데이터**에서, 기록이 없는 (사용자, 항목) 쌍 중 일부를 무작위로 골라 "부정 예시"로 쓰며 SGD로 행렬 분해를 학습하는 방법.

## 쉽게 말하면
도서관 대출 기록에는 "빌린 책"만 있고 "싫어서 안 빌린 책"은 없다. 안 빌린 책 전부가 싫은 책은 아니지만, 매번 몇 권을 무작위로 뽑아 "이 사람은 이 책보다 빌린 책을 더 좋아한다"고 가르치면 순위를 배울 수 있다. 전체 책장을 다 검사하는 대신 몇 권만 샘플로 보는 것이다.

## 자세히
- **문제**: 암묵적 피드백에서는 관측되지 않은 칸이 "싫음"인지 "몰라서 안 봄"인지 모호하다. Google ML 가이드는 SGD가 관측 안 된 항목을 다루기 어려워 **네거티브 샘플링이나 gravity가 필요**하다고 정리한다(WALS는 이 부분이 더 쉽다).
- **샘플링 방식**: 긍정 항목마다 무작위 항목 몇 개를 네거티브로 뽑는다. QMF 라이브러리의 BPR은 `--num_negative_samples`(기본 3)로 긍정 1개당 네거티브 개수를 정한다.
- **BPR(Bayesian Personalized Ranking)**: (사용자, 긍정 항목, 네거티브 항목) 삼중쌍을 뽑아 "긍정 점수 > 네거티브 점수"가 되도록 SGD로 학습하며, 사용자별 평균 AUC를 근사 최적화한다. Hogwild! 방식 비동기 병렬 갱신으로 희소 데이터에서 잘 확장된다.
- **장점**: 비관측 칸 전체를 계산하지 않아 큰 데이터에 가볍고, 손실 함수를 자유롭게 바꿀 수 있다(SGD의 유연성).
- **단점**: 무작위로 뽑은 네거티브가 사실은 좋아할 항목(거짓 부정)일 수 있고, 샘플링 방식에 결과가 민감하다. 일부 연구는 SGD+네거티브 샘플링이 수렴이 느리고 기울기가 불안정하다고 지적한다(해당 논문 주장).

## 그림으로 보기
```mermaid
flowchart TD
    D["사용자 u의 긍정 기록 i"] --> N["무작위로 항목 j 뽑기<br/>네거티브"]
    N --> T["삼중쌍 u, i, j"]
    T --> L["점수 i가 j보다 높아지도록 SGD 갱신"]
```
```mermaid
flowchart LR
    A["WALS<br/>모든 칸을 가중치로 반영"] --- B["BPR·SGD<br/>일부 칸만 샘플링"]
```

## 예시
```
./bpr --train_dataset=train.txt --nfactors=30 --nepochs=10 --num_negative_samples=3
```
입력은 `user_id item_id weight` 줄이고 BPR에서 weight는 항상 1이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 네거티브 샘플링 | 비관측 중 일부만 뽑아 학습, SGD 계열 |
| [중력 정규화](#gravity-regularization) | 비관측 전체의 예측을 0 쪽으로 끌어당기는 항 |
| [SGD와 WALS 비교](#sgd-vs-wals) | 학습 알고리즘 선택 문제 |

## 더 읽을거리
- [Matrix factorization (Google for Developers)](https://developers.google.com/machine-learning/recommendation/collaborative/matrix) — SGD vs WALS 비교표.
- [quora/qmf (GitHub)](https://github.com/quora/qmf) — BPR·WALS 구현과 옵션.
