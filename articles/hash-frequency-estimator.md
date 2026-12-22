# 해시 기반 빈도 추정

> 항목이 끝없이 생기는 **스트리밍 데이터**에서, 항목별 샘플링 확률(얼마나 자주 등장하는가)을 해시 배열 두 개와 지수이동평균만으로 추정해 [logQ 보정](#logq-correction)에 쓰는 방법(Yi 외, RecSys 2019).

## 쉽게 말하면
식당 입구에 "마지막으로 온 시각"과 "평균 방문 간격" 두 칸짜리 메모판이 번호별로 있다. 손님(항목)이 올 때마다 그 번호의 간격 평균을 갱신한다. 평균 간격이 짧을수록 자주 오는 손님이다. 손님 이름을 다 적을 수 없으니(어휘 목록 없음) 번호는 이름을 해시한 값으로 정한다.

## 자세히
(Yi 외 논문을 정리한 노트 calwoo.github.io의 요약을 열어 확인. 원논문 PDF는 직접 열지 못했으므로 세부 수치는 2차 정리 기준)
- **필요한 이유**: 배치 소프트맥스에서 항목이 배치에 뽑힐 확률 p̂_j를 알아야 logit에서 log p̂_j를 뺄 수 있다. 학습 분포가 시간에 따라 변하고 항목 수가 큰 환경에서는 고정 어휘 기반 카운트가 불가능하다.
- **알고리즘(노트의 알고리즘 2)**: 크기 H의 해시 배열 두 개와 해시 함수 h를 쓴다. A[h(y)]는 항목이 마지막으로 등장한 전역 스텝, B[h(y)]는 도착 간격의 지수이동평균. 항목 y가 스텝 t에 나타나면 B ← (1−α)·B + α·(t − A), A ← t. 추정 확률은 p̂(y) = 1 / B[h(y)].
- **학습률 α**: 실무에서 0.01을 보고. 크면 분포 변화에 빨리 적응하지만 정상 상태 분산이 커진다.
- **분산 학습**: 전역 스텝을 파라미터 서버로 공유해 추가 통신 없이 일관된 추정을 얻는다고 한다.
- **충돌 완화(알고리즘 3)**: 서로 독립인 해시를 여러 개 두고 추정값의 **최댓값**을 쓰면 같은 메모리에서 오차가 줄어든다. 시뮬레이션(항목 1,000개, 배열 크기 5,000, 배치 128)에서 해시 2~4개가 더 낮은 오차.
- **배치 크기와 관계**: 배치 소프트맥스에서는 p_j ≈ B·q_j로 근사하므로 배치 크기 B가 표본 확률에 반영된다.
- **효과(노트 인용)**: 위키피디아 링크 예측 Recall@10이 보정 0.1065 vs 비보정 0.0643, YouTube 오프라인(코퍼스 1,000만) Recall@10 0.2960 vs 0.2728, 라이브 A/B 참여 지표 +0.37% vs +0.20%. 노트 자체가 TL;DR의 "Recall@1 +8%"와 표의 숫자가 맞지 않는다고 경고하므로 원논문 확인이 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
    Y["배치에 항목 y 등장 (스텝 t)"] --> H["해시 h(y)"]
    H --> A["A: 마지막 등장 스텝"]
    H --> B["B: 도착 간격 EMA"]
    A --> U["B ← (1−α)B + α(t−A)"]
    B --> U
    U --> P["p̂(y) = 1 / B"]
    P --> L["logit − log p̂"]
```
```mermaid
flowchart TD
    M["다중 해시 m=2~4"] --> X["각 해시로 추정"]
    X --> Z["최댓값 사용 → 충돌 완화"]
```

## 예시
```python
def update(y, t, A, B, alpha=0.01, H=10**6):
    i = hash(y) % H
    B[i] = (1-alpha)*B[i] + alpha*(t - A[i])
    A[i] = t
    return 1.0 / B[i]          # p_hat(y)
```
처음 등장하는 항목은 B 초기값(예: 큰 값)에서 시작하므로 확률이 매우 작게 추정된다. 초기화 정책은 구현 선택이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정확한 카운터 | 정확하나 어휘가 고정돼야 함 |
| 해시 기반 간격 추정 | 어휘 없이 스트리밍, 충돌 오차 존재 |
| [logQ 보정](#logq-correction) | 추정 확률을 쓰는 쪽 |
| [배치 내 음성](#in-batch-negatives-sampling) | 확률이 필요한 이유가 되는 샘플링 방식 |

## 더 읽을거리
- [Sampling-Bias-Corrected Neural Modeling … (논문 정리 노트)](https://calwoo.github.io/notes/papers/sampling-bias-corrected-retrieval/) — 열어 읽은 2차 정리.
- [Sampling-Bias-Corrected Neural Modeling for Large Corpus Item Recommendations (Google Research)](https://research.google/pubs/sampling-bias-corrected-neural-modeling-for-large-corpus-item-recommendations/) — 원논문 페이지(검색 결과로만 확인).
