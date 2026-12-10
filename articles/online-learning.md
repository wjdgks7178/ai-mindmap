# 온라인 학습

> 온라인 학습(online learning)은 **데이터가 순서대로 들어올 때마다 모델을 조금씩 갱신**하는 방식이다. 전체 데이터를 한 번에 학습하는 배치 학습과 대비된다. "온라인"은 인터넷이 아니라 "서비스하며 계속"이라는 뜻이다.

## 쉽게 말하면
시험 범위를 한꺼번에 몰아 외우는 배치 학습과 달리, 매일 한 문제씩 풀고 틀린 것을 바로 고치며 감을 키우는 공부법이다. 새 유형이 나와도 곧바로 적응하지만, 최근 문제에만 쏠려 예전에 배운 것을 잊을 위험이 있다.

## 자세히
(Wikipedia "Online machine learning" 직접 확인, 2026-12-10.)
- 정의: 데이터가 순차적으로 도착하고, 각 단계에서 **다음 데이터를 위한 최선의 예측기를 갱신**한다. 배치 학습은 전체 학습 데이터로 한 번에 최선의 예측기를 만든다.
- 쓰는 상황: ① 데이터가 너무 커서 한 번에 못 올릴 때(out-of-core) ② 데이터 패턴이 시간에 따라 변해 계속 적응해야 할 때(가격 예측 등).
- 대표 알고리즘: **확률적 경사 하강법(SGD)**. 샘플 하나를 볼 때마다 `w_t = w_{t-1} - γ ∇V(...)`로 가중치를 갱신한다. 한 단계의 저장 공간이 O(d)로 일정하다. 이론 틀로는 **온라인 볼록 최적화(OCO)**가 있고, 목표는 후회(regret) 최소화다.
- 응용: 검색 광고 수익 최적화, 스팸 필터, 실시간 사기 탐지, 동적 가격 책정, 도로 교통 기반 경로 예측.
- 위험: [치명적 망각](#catastrophic-forgetting)(catastrophic interference). 점진 학습 기법으로 완화한다. LLM에도 학습 후 지속 적응을 위한 온라인 학습 관심이 커지고 있다고 Wikipedia는 적는다.
- 구현 도구: Vowpal Wabbit(out-of-core, 해싱 트릭), scikit-learn의 `partial_fit` 지원 알고리즘(Perceptron, SGD 분류기, 나이브 베이즈 등).
- 주의: 이상치·악의적 입력도 바로 학습에 반영되므로 입력 검증과 롤백이 필요하다(주장 아님, 설계 일반 원칙).

## 그림으로 보기
```mermaid
flowchart LR
  subgraph 배치["배치 학습"]
    D1["전체 데이터"] --> M1["한 번에 학습"] --> P1["배포"]
  end
  subgraph 온라인["온라인 학습"]
    X["새 데이터 1건"] --> U["모델 조금 갱신"] --> Y["다음 예측"]
    Y --> X
  end
```
```mermaid
sequenceDiagram
  participant S as 서비스
  participant M as 모델
  S->>M: 입력 x_t로 예측 요청
  M-->>S: 예측 ŷ_t
  S->>M: 정답 y_t 도착
  M->>M: 오차로 가중치 갱신
```

## 예시
- 스팸 필터: 사용자가 "스팸 신고"를 누를 때마다 분류기를 갱신한다.
- scikit-learn: `clf = SGDClassifier(); clf.partial_fit(X_batch, y_batch, classes=[0,1])`를 새 데이터가 올 때마다 호출.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 온라인 학습 | 데이터 도착 순서대로 점진 갱신 |
| 배치 학습 | 전체 데이터로 한 번에 학습 |
| [추론](#training-inference) | 학습된 모델로 예측만 함, 갱신 없음 |
| [데이터 드리프트](#data-drift) | 입력 분포가 변하는 현상, 온라인 학습이 대응책 중 하나 |

## 더 읽을거리
- [Online machine learning (Wikipedia)](https://en.wikipedia.org/wiki/Online_machine_learning) — 정의·SGD·OCO·구현 목록, 직접 읽음.
