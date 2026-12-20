# 투 타워 검색 모델

> 질의(사용자)와 후보(항목)를 각각 따로 임베딩 벡터로 바꾸는 "두 개의 탑"을 두고, 두 벡터의 내적으로 맞는 정도를 점수화해 수백만 후보 중 수백 개를 빠르게 뽑는 추천 후보 생성 모델.

## 쉽게 말하면
소개팅 주선자가 사람마다 "취향 프로필 카드"를 미리 만들어 두면, 새 사람이 와도 카드끼리 얼마나 가까운지만 비교하면 된다. 카드는 사용자 쪽과 항목 쪽을 각각 따로 만들기 때문에 항목 카드는 미리 만들어 색인에 넣어 둘 수 있다.

## 자세히
(TensorFlow Recommenders 튜토리얼 기준)
- **두 단계 구조**: 실서비스 추천은 보통 ① **검색(retrieval)**: 전체 후보에서 수백 개를 추리는 단계. 수백만 후보를 다루므로 계산 효율이 핵심 ② **랭킹(ranking)**: 그 후보를 미세 조정해 소수의 최종 추천을 고르는 단계.
- **구조**: 질의 모델이 질의 특징으로 고정 차원 임베딩을 만들고, 후보 모델이 후보 특징으로 같은 크기의 임베딩을 만든다. 두 출력의 곱(내적)이 친화도 점수이며 높을수록 잘 맞는다.
- **단순한 탑**: 사용자 ID를 `StringLookup`으로 정수로 바꾸고 `Embedding` 층에 넣는 것만으로도 고전 [행렬 분해](#matrix-factorization-recsys)와 정확히 같은 모델이다. 탑을 임의로 복잡하게 확장해도 마지막 출력이 `embedding_dimension` 크기면 된다. 튜토리얼은 차원 32를 쓰며, 차원이 크면 더 정확할 수 있으나 느리고 과적합하기 쉽다고 말한다.
- **학습**: 관측된 (사용자, 영화) 쌍이 양성, 보지 않은 영화는 암묵적 음성. 점수가 모든 다른 후보보다 높아야 정확하다. `tfrs.tasks.Retrieval`이 손실과 Top-K 지표를 묶는다. MovieLens 100k, 3 epoch 예에서 테스트 top-100 정확도 약 0.233이고 학습 때보다 훨씬 낮아 과적합과 "이미 본 영화 재추천" 문제를 원인으로 든다.
- **서빙**: 질의 모델 + 후보 쪽 **근사 최근접 이웃(ANN) 색인**(`BruteForce`는 소규모용, `ScaNN`은 수천만 후보를 빠르게 조회, 정확도는 약간 희생).
- **배치 내 음성의 편향**(Google Research, 샘플링 편향 보정 논문): 배치 안의 다른 항목을 음성으로 쓰면 인기 항목이 과대 표집되어 편향이 생기므로, 스트리밍 데이터에서 항목 빈도를 추정해 보정하는 알고리즘을 제안했다. YouTube의 대규모 검색 시스템(Neural Deep Retrieval)에 적용해 A/B 테스트에서 추천 품질 개선을 보고했다(주장).
- **항목-항목 추천**: 두 탑을 모두 항목 탑으로 하고 (질의 항목, 후보 항목) 쌍(예: 상세 페이지 클릭)으로 학습한다.

## 그림으로 보기
```mermaid
flowchart LR
    Q["사용자 특징"] --> QT["질의 탑"] --> QE["질의 임베딩"]
    C["항목 특징"] --> CT["후보 탑"] --> CE["후보 임베딩"]
    QE --> D["내적 = 점수"]
    CE --> D
```
```mermaid
flowchart TD
    A["오프라인: 모든 항목을 후보 탑으로 임베딩"] --> B["ANN 색인 (ScaNN 등)"]
    U["온라인: 사용자 → 질의 탑"] --> L["색인에서 근접 항목 조회"]
    B --> L
    L --> R["후보 수백 개 → 랭킹 단계"]
```

## 예시
```python
import tensorflow_recommenders as tfrs
index = tfrs.layers.factorized_top_k.ScaNN(model.user_model)
index.index_from_dataset(tf.data.Dataset.zip((movies.batch(100), movies.batch(100).map(model.movie_model))))
_, titles = index(tf.constant(["42"]))
```
사용자 ID만 쓰던 탑에 사용자 연령대·최근 시청 이력, 항목 탑에 장르·제목 텍스트 임베딩을 더하면 콜드 스타트 완화에도 도움이 된다(튜토리얼의 다음 단계 제안).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 투 타워(검색) | 두 탑이 독립 → 항목 임베딩 사전 계산·ANN 가능 |
| 랭킹 모델 | 사용자·항목 특징을 함께 입력, 더 정밀하지만 느림 |
| [행렬 분해](#matrix-factorization-recsys) | 탑이 ID 임베딩뿐인 투 타워 |
| [추천의 3단계](#recsys-three-stage-pipeline) | 투 타워는 첫 단계(후보 생성)에 해당 |

## 더 읽을거리
- [TFRS: 기본 검색 튜토리얼](https://www.tensorflow.org/recommenders/examples/basic_retrieval) — 두 탑 구현과 ScaNN 서빙.
- [Sampling-Bias-Corrected Neural Modeling for Large Corpus Item Recommendations](https://research.google/pubs/sampling-bias-corrected-neural-modeling-for-large-corpus-item-recommendations/) — 배치 내 음성 편향 보정.
