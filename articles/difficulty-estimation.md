# 난이도 추정

> 난이도 추정은 추론 시점의 계산 예산(test-time compute)을 문제마다 다르게 쓰려고, **그 문제를 모델이 얼마나 풀 수 있을지 미리 가늠하는 일**이다. Snell 등(2024)은 사람이 붙인 난이도 대신 **모델 자신의 정답률**로 난이도 구간을 나눴다.

## 쉽게 말하면
시험 시간이 정해진 학생이 쉬운 문제는 빨리 풀고, 어려운 문제에 시간을 몰아 쓰는 것과 같다. 문제를 풀기 전에 "이건 쉬워", "이건 어려워"를 어림잡을 수 있어야 시간 배분이 가능하다. 단, 아예 풀 수 없는 문제에 시간을 쏟아도 소용이 없다.

## 자세히
「Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters」(Snell·Lee·Xu·Kumar, arXiv 2408.03314, ICLR 2025)를 초록과 요약으로 확인했다.
- **핵심**: 프롬프트마다 추정한 난이도에 따라 추론 계산량을 **적응적으로 배분**하는 "compute-optimal" 전략. 균일하게 N개를 뽑는 Best-of-N 기준보다 test-time 계산 효율을 4배 넘게 개선할 수 있다고 보고한다(논문 주장).
- **난이도 정의**: 사람이 붙인 등급이 아니라 **기본 모델의 정답률(pass rate)로 구간(bin)을 나눈다**. 이 모델 기준 구간이 MATH의 수작업 난이도보다 test-time 계산의 효과를 더 잘 예측했다고 한다.
- **적응 선택**: 난이도에 따라 두 방식 사이를 고른다 — 순차적으로 답을 고쳐 쓰는 **수정(revision)**과 후보를 넓게 뽑아 검증기(PRM)로 찾는 **탐색(search)**. 쉬운 문제는 수정이 유리하고, 어려운 문제는 탐색이 유리하다는 취지(요약 기반).
- **효과**: 탐색은 PRM best-of-N을 최대 약 4배 적은 계산으로, 수정은 최대 4배 적은 계산으로 앞설 수 있다는 보고.
- **한계**: 기본 모델이 어느 정도 풀 가능성이 있는 문제에서 효과가 크다. 후속 연구는 질의별 추정에 보조 모델 학습이 필요하다는 점이나, 대부분의 test-time 확장이 여전히 모든 질의에 균일하게 계산을 쓴다는 점을 지적한다(2025 밴딧 논문).
- 실무 단서: 어림 난이도는 길이·분야·작은 모델의 정답률·모델 불확실성(샘플 간 일치도) 등으로 추정한다(일반 방법).

## 그림으로 보기
```mermaid
flowchart LR
  Q["프롬프트"] --> E["난이도 추정<br/>예: 정답률 구간"]
  E --> E1["쉬움"]
  E --> E2["중간"]
  E --> E3["어려움"]
  E1 --> A1["적은 샘플 또는 수정"]
  E2 --> A2["중간 샘플"]
  E3 --> A3["넓은 탐색 + 검증기"]
```
```mermaid
flowchart TD
  P["같은 총예산"] --> U["균일 배분<br/>쉬운 문제에 낭비"]
  P --> C["적응 배분<br/>어려운 문제에 집중"]
  C --> R["더 높은 정확도 또는 더 낮은 비용"]
```

## 예시
- 고객 문의 봇: 간단한 문의는 모델 호출 1번, 계산·정책 해석이 얽힌 문의는 5번 샘플링 후 [다수결](#majority-voting)로 확정.
- 난이도 확인용으로 작은 모델이 같은 문제를 4번 풀어 일치율이 낮으면 어려운 문제로 분류해 큰 모델·많은 샘플을 배정한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 난이도 추정 | 문제별로 필요한 계산량을 가늠 |
| [Best-of-N](#best-of-n) | 모든 문제에 같은 N을 쓰는 기본 전략 |
| [Test-time compute](#test-time-compute) | 추론 때 쓰는 계산량 전체 개념 |
| [compute-optimal 배분](#compute-optimal-allocation) | 추정한 난이도로 배분을 최적화하는 상위 노드 |

## 더 읽을거리
- [Scaling LLM Test-Time Compute Optimally (arXiv 2408.03314)](https://arxiv.org/abs/2408.03314) — 원 논문.
- [Paper Breakdown (theorempath)](https://theorempath.com/papers/scaling-test-time-compute) — 해설.
- [Strategic Scaling of Test-Time Compute: A Bandit Learning Approach](https://arxiv.org/pdf/2506.12721) — 질의 간 배분 후속 연구.
