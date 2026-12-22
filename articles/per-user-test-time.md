# 사용자별 테스트 시점

> 테스트 기준 시점 t0를 **사용자마다 다르게**(예: 각 사용자의 마지막 상호작용 직전) 두는 평가 방식. leave-one-out이 대표 사례로, 사용자 **지역 시간축**은 지키지만 전역 시간축은 지키지 못한다.

## 쉽게 말하면
학생마다 "자기 마지막 일기를 시험 문제"로 삼는 방식이다. 각자의 과거만 보면 공정해 보이지만, 같은 날 다른 학생의 일기가 학습에 들어갈 수 있다.

## 자세히
(arXiv 2010.11060 기준)
- **정의**: 사용자 u의 상호작용이 n개이면 앞 n−1개로 학습·마지막 1개로 테스트(leave-last-one-out). t0가 사용자마다 다르다.
- **장점**: 사용자 단위로는 과거→미래 방향. 모든 사용자를 평가할 수 있고 구현이 단순.
- **단점**: 다른 사용자의 **미래**(테스트 시점 이후) 상호작용이 학습에 포함될 수 있어 협업 필터링은 미래 정보를 학습한다. 이 논문은 이것이 미래 아이템 추천을 낳는다고 보인다.
- **대안**: [전역 시간 분할](#global-temporal-split)로 하나의 t0를 쓰거나, 사용자별 t0를 쓰되 학습 데이터를 그 시점 이전으로 제한하는 엄격 타임라인(해석).
- 지금도 많은 논문이 leave-one-out을 기본으로 쓴다(논문 지적: mainstream setting).

## 그림으로 보기
```mermaid
flowchart LR
    U1["사용자1: 마지막=3월"] --> L["leave-one-out"]
    U2["사용자2: 마지막=8월"] --> L
    L --> N["사용자1 테스트 때 8월 데이터가 학습에 있음 → 누수"]
```
```mermaid
flowchart TD
    A["사용자별 t0"] --> B["지역 시간축 O"] --> C["전역 시간축 X"]
```

## 예시
```python
last = df.sort_values("ts").groupby("user").tail(1)
test = last; train = df.drop(last.index)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 사용자별 t0 | 개별 시점 |
| 전역 t0 | 하나의 시점 |
| [무작위 분할](#random-split-leak) | 시간 무시 |

## 더 읽을거리
- [A Critical Study on Data Leakage in Recommender System Offline Evaluation (arXiv 2010.11060)](https://arxiv.org/abs/2010.11060) — leave-one-out의 누수.
