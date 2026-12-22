# 무작위 분할의 누수

> 상호작용을 시간 순서와 무관하게 **무작위로** 학습·테스트로 나누면, 테스트 예제보다 **미래의 데이터**로 학습하는 누수가 생긴다.

## 쉽게 말하면
일기 100일치를 무작위로 섞어 80일은 공부용, 20일은 시험용으로 나누면 "시험용 3월 5일"을 "공부용 3월 7일" 내용으로 맞힐 수 있다. 현실에선 3월 7일을 아직 모른다.

## 자세히
(arXiv 2010.11060 Table 2 기준)
- **흔한 분할 4종**: ① **random-split-by-ratio**(상호작용의 일부를 무작위로 테스트) ② **random-split-by-user**(일부 사용자 전체를 테스트) ③ **leave-one-out**(각 사용자의 마지막 1건을 테스트) ④ **split-by-timepoint**(기준 시점 이후를 테스트).
- **전역 시간축**: 무작위 두 방식은 시간 순서를 보지 않으므로 사용자 **지역 시간축**도 전역 시간축도 지키지 않아 누수가 있다. leave-one-out은 한 사용자의 지역 시간축은 지키지만(자신의 과거만으로 마지막을 예측) 다른 사용자의 미래 행동이 학습에 섞이므로 전역 누수가 남는다.
- **영향**: 트렌드(신제품 출시)가 있는 데이터에서 미래 항목을 추천하는 오류, 모델 순위의 불안정([추천 평가의 데이터 누수](#data-leakage-recsys)).
- **대안**: [전역 시간 분할](#global-temporal-split).
- 교육 시 "무작위 분할은 시계열이 아닌 데이터에서나 안전"을 강조(해석).

## 그림으로 보기
```mermaid
flowchart LR
    D["전체 상호작용"] --> R["무작위 섞기"] --> TR["학습"]
    R --> TE["테스트"]
    TE -.-> L["테스트보다 미래 항목이 학습에 있음"]
```
```mermaid
flowchart TD
    A["random-by-ratio"] --> X["누수 있음"]
    B["random-by-user"] --> X
    C["leave-one-out"] --> Y["지역은 OK, 전역은 누수"]
    D["split-by-timepoint"] --> Z["누수 없음"]
```

## 예시
```python
train, test = train_test_split(df, test_size=0.2, random_state=0)   # 시간 무시 → 누수
```

## 헷갈리는 것과 비교
| 분할 | 전역 시간축 | 누수 |
|---|---|---|
| 무작위 비율 | 무시 | 있음 |
| leave-one-out | 지역만 | 전역 누수 |
| 시점 기준 | 준수 | 없음 |

## 더 읽을거리
- [A Critical Study on Data Leakage in Recommender System Offline Evaluation (arXiv 2010.11060)](https://arxiv.org/abs/2010.11060) — 분할 전략 표.
